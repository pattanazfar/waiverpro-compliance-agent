from __future__ import annotations

from pathlib import Path

from .comparator import summarize
from .io_utils import ensure_dirs, write_json, write_jsonl
from .schema import ComparisonRecord, RouteCapture


def write_reports(
    output_dir: Path,
    captures: list[RouteCapture],
    results: list[ComparisonRecord],
    guideline_source: Path | str | None = None,
    parsed_pages: int | None = None,
) -> dict[str, Path]:
    output_dir = output_dir.resolve()
    data_dir = output_dir / "data"
    ensure_dirs(output_dir, data_dir)

    summary = summarize(results, captures)
    json_path = data_dir / "comparison_results.json"
    jsonl_path = data_dir / "comparison_results.jsonl"
    summary_path = data_dir / "summary.json"
    markdown_path = output_dir / "compliance_report.md"

    write_json(json_path, results)
    write_jsonl(jsonl_path, results)
    write_json(summary_path, summary)
    markdown_path.write_text(
        _markdown(summary, captures, results, guideline_source, parsed_pages, jsonl_path),
        encoding="utf-8",
    )

    return {
        "summary": summary_path,
        "json": json_path,
        "jsonl": jsonl_path,
        "markdown": markdown_path,
    }


def _markdown(
    summary: dict[str, object],
    captures: list[RouteCapture],
    results: list[ComparisonRecord],
    guideline_source: Path | str | None,
    parsed_pages: int | None,
    trace_path: Path,
) -> str:
    captured_count = sum(1 for capture in captures if capture.status == "captured")
    component_count = sum(len(capture.elements) for capture in captures)
    discrepancies = [result for result in results if result.status == "mismatch"]
    manual_review = [result for result in results if result.status == "needs_review"]
    passes = [result for result in results if result.status == "match"]

    lines: list[str] = [
        "# WaiverPro Documentation Compliance Report",
        "",
        "> This is an automated compliance check, not a replacement for manual QA or product-owner review.",
        "",
        f"Generated at: `{summary['generated_at']}`",
        "",
        "## Summary",
        "",
        f"- Guideline source: `{_cell(guideline_source)}`",
        f"- Parsed pages: {_cell(parsed_pages)}",
        f"- Parsed rules: {len(results)}",
        f"- Captured routes: {captured_count} / {len(captures)}",
        f"- Extracted UI components: {component_count}",
        f"- Discrepancies: {len(discrepancies)}",
        f"- Manual review items: {len(manual_review)}",
        f"- Automated passes: {len(passes)}",
        f"- Comparison trace: `{trace_path}`",
        "",
        "## Method",
        "",
        "This agent uses structured guideline rules derived from the WaiverPro manual as a retrieval layer. Each check is tied to a guideline section citation, a UI element type, captured selector evidence, screenshot evidence when available, and a rule-specific discrepancy explanation. Text labels and placeholders are used to identify UI elements; the primary target is UI structure and behavior, not global page text matching.",
        "",
        "## Discrepancies",
        "",
    ]

    if not discrepancies:
        lines.append("No high-confidence automated discrepancies were found.")
    else:
        for index, result in enumerate(discrepancies, start=1):
            lines.extend(_readable_item(index, result))

    lines.extend(["", "## Manual Review Queue", ""])
    if not manual_review:
        lines.append("No checks are blocked by missing captures or ambiguous route mapping.")
    else:
        for index, result in enumerate(manual_review, start=1):
            lines.extend(_readable_item(index, result))

    lines.extend(["", "## Automated Passes", ""])
    if not passes:
        lines.append("No automated passes were recorded.")
    else:
        for index, result in enumerate(passes, start=1):
            lines.extend(_readable_item(index, result))

    lines.extend(["", "## Capture Coverage", ""])
    for capture in captures:
        lines.extend(
            [
                f"### `{capture.page_url}`",
                "",
                f"- Status: {capture.status}",
                f"- Final URL: {_cell(capture.final_url)}",
                f"- Components extracted: {len(capture.elements)}",
                f"- Screenshot: {_cell(capture.screenshot_path)}",
                f"- Error: {_cell(capture.error)}",
                "",
            ]
        )

    lines.extend(
        [
            "",
            "## Canonical Data Files",
            "",
            "The readable Markdown above is intentionally concise. The complete canonical records are written to:",
            "",
            "- `data/ui_state.json` - extracted UI data with `page_url`, `component_type`, `component_selector`, `actual_text_content`, `screenshot_path`, and `retrieved_at`.",
            "- `data/comparison_results.json` - full comparison output with all assignment-required fields.",
            "- `data/comparison_results.jsonl` - one comparison record per line for audit/trace review.",
            "",
            "## False-Report Controls",
            "",
            "- A route or modal that fails to capture is marked `needs_review`, not `mismatch`.",
            "- A mismatch is only emitted when the rendered UI state was captured successfully and the expected guideline text was not found.",
            "- Every record includes the guideline section, screenshot path when available, timestamp, component type, selector when matched, and confidence.",
        ]
    )
    return "\n".join(lines) + "\n"


def _readable_item(index: int, result: ComparisonRecord) -> list[str]:
    actual = _display_actual(result)
    return [
        f"### {index}. {result.guideline_reference}",
        "",
        f"- Page URL: {_cell(result.page_url)}",
        f"- Component type: {_cell(result.component_type)}",
        f"- Component selector: {_cell(result.component_selector)}",
        f"- Actual text content: {actual}",
        f"- Expected text content: {_cell(result.expected_text_content)}",
        f"- Guideline reference: {_cell(result.guideline_reference)}",
        f"- Discrepancy flag: {str(result.discrepancy_flag).lower()}",
        f"- Discrepancy reason: {_cell(result.discrepancy_reason)}",
        f"- Screenshot path: {_cell(result.screenshot_path)}",
        f"- Retrieved at: {_cell(result.retrieved_at)}",
        "",
    ]


def _display_actual(result: ComparisonRecord) -> str:
    if result.actual_text_content:
        return _cell(result.actual_text_content)
    if result.status == "mismatch":
        return f"No captured {result.component_type} candidate found on this UI state."
    return "None"


def _cell(value: object) -> str:
    if value is None or value == "":
        return "None"
    text = str(value).replace("Â©", "©").replace("\n", " ").replace("\r", " ")
    text = text.replace("|", "\\|")
    return text.strip()
