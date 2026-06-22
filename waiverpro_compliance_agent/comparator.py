from __future__ import annotations

import re
from collections import defaultdict

from .rules import GUIDELINE_RULES
from .schema import ComparisonRecord, GuidelineRule, RouteCapture, UIElement, utc_now


def normalize_text(value: str | None) -> str:
    if not value:
        return ""
    value = value.replace("©", "(c)")
    return re.sub(r"\s+", " ", value).strip().casefold()


def compare(captures: list[RouteCapture], rules: list[GuidelineRule] | None = None) -> list[ComparisonRecord]:
    rules = rules or GUIDELINE_RULES
    captures_by_route = {capture.page_url: capture for capture in captures}
    results: list[ComparisonRecord] = []

    for rule in rules:
        capture = captures_by_route.get(rule.page_url)
        if capture is None:
            results.append(_needs_review(rule, "No capture exists for this route or UI state.", None))
            continue
        if capture.status != "captured":
            reason = f"Route/UI state was not captured successfully: {capture.error or capture.status}"
            results.append(_needs_review(rule, reason, capture))
            continue

        if rule.match_strategy == "interaction_changes_state":
            results.append(_compare_interaction(rule, capture))
            continue

        matched = _find_match(rule, capture.elements)
        if matched is not None:
            results.append(
                ComparisonRecord(
                    page_url=rule.page_url,
                    component_type=rule.component_type,
                    component_selector=matched.component_selector,
                    actual_text_content=matched.actual_text_content,
                    expected_text_content=rule.expected_text_content,
                    guideline_reference=rule.guideline_reference,
                    discrepancy_flag=False,
                    discrepancy_reason="Expected guideline text was found in the captured rendered UI state.",
                    screenshot_path=matched.screenshot_path or capture.screenshot_path,
                    retrieved_at=matched.retrieved_at,
                    status="match",
                    confidence="high",
                    rule_id=rule.rule_id,
                    metadata={"match_strategy": rule.match_strategy},
                )
            )
        else:
            evidence = _mismatch_evidence(capture.elements, rule.component_type)
            results.append(
                ComparisonRecord(
                    page_url=rule.page_url,
                    component_type=rule.component_type,
                    component_selector=evidence["component_selector"],
                    actual_text_content=evidence["actual_text_content"],
                    expected_text_content=rule.expected_text_content,
                    guideline_reference=rule.guideline_reference,
                    discrepancy_flag=True,
                    discrepancy_reason=_mismatch_reason(rule, capture, evidence),
                    screenshot_path=capture.screenshot_path,
                    retrieved_at=capture.retrieved_at,
                    status="mismatch",
                    confidence="medium",
                    rule_id=rule.rule_id,
                    metadata={
                        "match_strategy": rule.match_strategy,
                        "captured_element_count": len(capture.elements),
                        "candidate_count": evidence["candidate_count"],
                        "evidence_basis": evidence["basis"],
                    },
                )
            )

    return results


def _compare_interaction(rule: GuidelineRule, capture: RouteCapture) -> ComparisonRecord:
    started = bool(capture.metadata.get("started_recovery"))
    before_url = capture.metadata.get("before_url")
    after_url = capture.metadata.get("after_url")
    changed_url = capture.metadata.get("changed_url")
    changed_text = capture.metadata.get("changed_text")
    has_recovery_ui = capture.metadata.get("has_recovery_ui")

    actual = (
        "Forgot password click started recovery"
        if started
        else (
            "Forgot password click did not start a visible recovery flow "
            f"(changed_url={changed_url}, changed_text={changed_text}, has_recovery_ui={has_recovery_ui}, "
            f"before_url={before_url}, after_url={after_url})"
        )
    )
    reason = (
        "The click changed the page URL or visible recovery UI, so the interaction satisfies the guideline."
        if started
        else (
            "The guideline says the Forgot your password? link should begin recovery, but after clicking it the captured UI did not show a URL change or visible recovery UI. "
            "This is a functional UI discrepancy, not a text-label mismatch."
        )
    )

    return ComparisonRecord(
        page_url=rule.page_url,
        component_type=rule.component_type,
        component_selector="text=Forgot your password?",
        actual_text_content=actual,
        expected_text_content=rule.expected_text_content,
        guideline_reference=rule.guideline_reference,
        discrepancy_flag=not started,
        discrepancy_reason=reason,
        screenshot_path=capture.screenshot_path,
        retrieved_at=capture.retrieved_at,
        status="match" if started else "mismatch",
        confidence="high",
        rule_id=rule.rule_id,
        metadata={
            "match_strategy": rule.match_strategy,
            "before_url": before_url,
            "after_url": after_url,
            "changed_url": changed_url,
            "changed_text": changed_text,
            "has_recovery_ui": has_recovery_ui,
        },
    )


def summarize(results: list[ComparisonRecord], captures: list[RouteCapture]) -> dict[str, object]:
    by_status: dict[str, int] = defaultdict(int)
    for result in results:
        by_status[result.status] += 1

    failed_captures = [
        {
            "page_url": capture.page_url,
            "status": capture.status,
            "error": capture.error,
            "screenshot_path": capture.screenshot_path,
        }
        for capture in captures
        if capture.status != "captured"
    ]

    return {
        "generated_at": utc_now(),
        "total_rules": len(results),
        "matches": by_status.get("match", 0),
        "mismatches": by_status.get("mismatch", 0),
        "needs_review": by_status.get("needs_review", 0),
        "failed_captures": failed_captures,
    }


def _find_match(rule: GuidelineRule, elements: list[UIElement]) -> UIElement | None:
    expected = normalize_text(rule.expected_text_content)
    if not expected:
        return None

    preferred = [element for element in elements if element.component_type == rule.component_type]
    candidates = preferred or elements

    for element in candidates:
        actual = normalize_text(_searchable_text(element))
        if not actual:
            continue
        if rule.match_strategy in {"contains", "placeholder_or_text", "label_or_type"} and expected in actual:
            return element
        if rule.match_strategy == "exact" and expected == actual:
            return element

    # Some UI libraries split labels across nested spans. Fall back to page-level text only for
    # broad text/navigation rules. Inputs must be proven from input metadata, not nearby headings.
    if rule.component_type == "input":
        return None

    all_text = normalize_text(" ".join(_searchable_text(element) for element in elements))
    if expected in all_text:
        return UIElement(
            page_url=rule.page_url,
            component_type=rule.component_type,
            component_selector="page-text-fallback",
            actual_text_content=rule.expected_text_content,
            screenshot_path=elements[0].screenshot_path if elements else None,
        )
    return None


def _searchable_text(element: UIElement) -> str:
    parts = [element.actual_text_content or ""]
    for key in ("placeholder", "aria_label", "label", "value", "name", "type"):
        value = element.metadata.get(key)
        if value:
            parts.append(str(value))
    return " ".join(parts)


def _mismatch_evidence(elements: list[UIElement], component_type: str) -> dict[str, object]:
    same_type = [
        element
        for element in elements
        if element.component_type == component_type and _searchable_text(element).strip()
    ]
    candidates = same_type
    basis = "same component_type"

    if not candidates:
        return {
            "component_selector": None,
            "actual_text_content": None,
            "candidate_count": 0,
            "basis": f"no captured {component_type} components",
        }

    limited = candidates[:5]
    selector_text = " | ".join(
        f"{element.component_selector}: {_searchable_text(element)}" for element in limited
    )
    selectors = " | ".join(element.component_selector for element in limited if element.component_selector)

    return {
        "component_selector": selectors or None,
        "actual_text_content": selector_text[:1800],
        "candidate_count": len(candidates),
        "basis": basis,
    }


def _mismatch_reason(rule: GuidelineRule, capture: RouteCapture, evidence: dict[str, object]) -> str:
    expected = rule.expected_text_content or "the expected content"
    candidate_count = evidence.get("candidate_count", 0)
    basis = evidence.get("basis", "captured UI")
    if candidate_count:
        return (
            f"The guideline expects `{expected}` for a `{rule.component_type}` on `{rule.page_url}`, "
            f"but that exact text was not found after capturing the rendered page. "
            f"The report lists {candidate_count} captured candidate component(s) using {basis} so the mismatch can be reproduced from the screenshot and selectors."
        )
    return (
        f"The guideline expects `{expected}` for a `{rule.component_type}` on `{rule.page_url}`, "
        "but no visible captured UI text was available for that component type in the rendered page state. "
        "Because the route itself was captured successfully, this is treated as a discrepancy instead of a missing-capture review item."
    )


def _page_excerpt(elements: list[UIElement]) -> str | None:
    snippets = []
    seen = set()
    for element in elements:
        text = element.actual_text_content
        if not text or text in seen:
            continue
        seen.add(text)
        snippets.append(text)
        if len(snippets) >= 12:
            break
    if not snippets:
        return None
    return " | ".join(snippets)[:1500]


def _needs_review(rule: GuidelineRule, reason: str, capture: RouteCapture | None) -> ComparisonRecord:
    return ComparisonRecord(
        page_url=rule.page_url,
        component_type=rule.component_type,
        component_selector=None,
        actual_text_content=None,
        expected_text_content=rule.expected_text_content,
        guideline_reference=rule.guideline_reference,
        discrepancy_flag=False,
        discrepancy_reason=reason,
        screenshot_path=capture.screenshot_path if capture else None,
        retrieved_at=capture.retrieved_at if capture else utc_now(),
        status="needs_review",
        confidence="low",
        rule_id=rule.rule_id,
        metadata={"capture_status": capture.status if capture else "missing"},
    )
