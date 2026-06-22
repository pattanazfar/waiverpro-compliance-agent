from __future__ import annotations

from pathlib import Path
from typing import Any

from .config import AgentConfig
from .io_utils import ensure_dirs, write_json
from .rules import AUTH_ROUTES, PUBLIC_ROUTES
from .schema import RouteCapture, UIElement, utc_now


DOM_COLLECTOR = r"""
() => {
  const visible = (el) => {
    const style = window.getComputedStyle(el);
    const rect = el.getBoundingClientRect();
    return style && style.visibility !== "hidden" && style.display !== "none" && rect.width > 0 && rect.height > 0;
  };
  const textOf = (el) => {
    const tag = el.tagName.toLowerCase();
    if (tag === "input" || tag === "textarea" || tag === "select") {
      const inputBits = [
        el.value,
        el.getAttribute("placeholder"),
        el.getAttribute("aria-label"),
        el.getAttribute("name"),
        el.getAttribute("title")
      ].filter(Boolean);
      return inputBits.join(" ").replace(/\s+/g, " ").trim();
    }
    const bits = [
      el.innerText,
      el.getAttribute("aria-label"),
      el.getAttribute("placeholder"),
      el.getAttribute("title"),
      el.value
    ].filter(Boolean);
    return bits.join(" ").replace(/\s+/g, " ").trim();
  };
  const selectorFor = (el) => {
    if (el.id) return `#${CSS.escape(el.id)}`;
    const testId = el.getAttribute("data-testid") || el.getAttribute("data-test");
    if (testId) return `[data-testid="${CSS.escape(testId)}"]`;
    const parts = [];
    let node = el;
    while (node && node.nodeType === Node.ELEMENT_NODE && parts.length < 5) {
      let part = node.tagName.toLowerCase();
      const role = node.getAttribute("role");
      if (role) part += `[role="${role}"]`;
      const parent = node.parentElement;
      if (parent) {
        const same = Array.from(parent.children).filter((child) => child.tagName === node.tagName);
        if (same.length > 1) part += `:nth-of-type(${same.indexOf(node) + 1})`;
      }
      parts.unshift(part);
      node = parent;
    }
    return parts.join(" > ");
  };
  const typeOf = (el) => {
    const tag = el.tagName.toLowerCase();
    const role = (el.getAttribute("role") || "").toLowerCase();
    if (/^h[1-6]$/.test(tag)) return "heading";
    if (tag === "button" || role === "button" || el.type === "button" || el.type === "submit") return "button";
    if (tag === "a" || role === "link" || role === "menuitem") return "navigation_item";
    if (tag === "input" || tag === "textarea" || tag === "select") return "input";
    if (tag === "th" || tag === "td") return "table_cell";
    return "text_block";
  };
  const nodes = Array.from(document.querySelectorAll("h1,h2,h3,h4,h5,h6,button,a,input,textarea,select,th,td,[role='button'],[role='link'],[role='menuitem'],[aria-label],p,span,label,div"));
  const seen = new Set();
  return nodes
    .filter(visible)
    .map((el) => ({
      component_type: typeOf(el),
      component_selector: selectorFor(el),
      actual_text_content: textOf(el),
      tag: el.tagName.toLowerCase(),
      role: el.getAttribute("role"),
      placeholder: el.getAttribute("placeholder"),
      aria_label: el.getAttribute("aria-label"),
      name: el.getAttribute("name"),
      type: el.getAttribute("type"),
      value: el.value || null
    }))
    .filter((item) => item.actual_text_content)
    .filter((item) => {
      const key = `${item.component_type}|${item.component_selector}|${item.actual_text_content}`;
      if (seen.has(key)) return false;
      seen.add(key);
      return true;
    });
}
"""


class ExtractionError(RuntimeError):
    pass


def _safe_name(route: str) -> str:
    cleaned = route.strip("/").replace("/", "__").replace(":", "__")
    return cleaned or "landing"


def _url(base: str, route: str) -> str:
    if route == "/":
        return base
    return base.rstrip("/") + route


def _import_playwright():
    try:
        from playwright.sync_api import sync_playwright
    except ImportError as exc:
        raise ExtractionError(
            "Python Playwright is not installed. Run `python -m pip install -r requirements.txt` "
            "and then `python -m playwright install chromium`."
        ) from exc
    return sync_playwright


def run_extraction(config: AgentConfig) -> list[RouteCapture]:
    sync_playwright = _import_playwright()
    ensure_dirs(config.output_dir, config.data_dir, config.screenshots_dir)

    captures: list[RouteCapture] = []
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=config.headless)
        context = browser.new_context(viewport={"width": 1440, "height": 1000})
        page = context.new_page()
        page.set_default_timeout(config.timeout_ms)

        for route in PUBLIC_ROUTES:
            captures.append(_capture_route(page, config, route))
            if route == "/login":
                captures.append(_capture_forgot_password_interaction(page, config))

        _login(page, config)
        for route in AUTH_ROUTES:
            captures.append(_capture_route(page, config, route))
            if route == "/dashboard/my-applications":
                captures.append(_capture_new_application_modal(page, config))
            if route == "/dashboard/tickets":
                captures.append(_capture_new_ticket_modal(page, config))

        context.close()
        browser.close()

    write_json(config.data_dir / "ui_state.json", captures)
    return captures


def _login(page: Any, config: AgentConfig) -> None:
    page.goto(_url(config.site_url, "/login"), wait_until="domcontentloaded")
    page.wait_for_load_state("networkidle")
    _fill_first(page, ["input[type='email']", "input[name='email']", "input[placeholder*='@']", "input"], config.email)
    _fill_first(page, ["input[type='password']", "input[name='password']"], config.password)
    _click_first(page, ["button:has-text('Login')", "button[type='submit']", "[role='button']:has-text('Login')"])
    page.wait_for_load_state("networkidle")
    if "/dashboard" not in page.url:
        try:
            page.wait_for_url("**/dashboard/**", timeout=8000)
        except Exception as exc:
            raise ExtractionError(f"Login did not reach an authenticated dashboard page. Final URL: {page.url}") from exc


def _fill_first(page: Any, selectors: list[str], value: str) -> None:
    last_error: Exception | None = None
    for selector in selectors:
        try:
            locator = page.locator(selector).first
            locator.wait_for(state="visible", timeout=4000)
            locator.fill(value)
            return
        except Exception as exc:
            last_error = exc
    raise ExtractionError(f"Could not fill any selector from {selectors}") from last_error


def _click_first(page: Any, selectors: list[str]) -> None:
    last_error: Exception | None = None
    for selector in selectors:
        try:
            locator = page.locator(selector).first
            locator.wait_for(state="visible", timeout=4000)
            locator.click()
            return
        except Exception as exc:
            last_error = exc
    raise ExtractionError(f"Could not click any selector from {selectors}") from last_error


def _capture_route(page: Any, config: AgentConfig, route: str, retries: int = 2) -> RouteCapture:
    screenshot = config.screenshots_dir / f"{_safe_name(route)}.png"
    error: str | None = None
    for attempt in range(1, retries + 2):
        try:
            page.goto(_url(config.site_url, route), wait_until="domcontentloaded")
            page.wait_for_load_state("networkidle")
            page.screenshot(path=str(screenshot), full_page=True)
            elements = _collect_elements(page, route, screenshot)
            return RouteCapture(
                page_url=route,
                status="captured",
                final_url=page.url,
                screenshot_path=str(screenshot),
                retrieved_at=utc_now(),
                elements=elements,
                metadata={"attempt": attempt, "element_count": len(elements)},
            )
        except Exception as exc:
            error = str(exc)
    return RouteCapture(
        page_url=route,
        status="failed",
        final_url=getattr(page, "url", None),
        screenshot_path=str(screenshot) if screenshot.exists() else None,
        retrieved_at=utc_now(),
        error=error,
    )


def _capture_forgot_password_interaction(page: Any, config: AgentConfig) -> RouteCapture:
    route = "interaction:forgot-password"
    screenshot = config.screenshots_dir / "interaction__forgot-password.png"
    try:
        page.goto(_url(config.site_url, "/login"), wait_until="domcontentloaded")
        page.wait_for_load_state("networkidle")
        before_url = page.url
        before_text = _visible_page_text(page)

        _click_first(
            page,
            [
                "text=Forgot your password?",
                "a:has-text('Forgot')",
                "button:has-text('Forgot')",
                "[role='link']:has-text('Forgot')",
                "[role='button']:has-text('Forgot')",
            ],
        )
        page.wait_for_timeout(1000)
        try:
            page.wait_for_load_state("networkidle", timeout=5000)
        except Exception:
            pass

        after_url = page.url
        after_text = _visible_page_text(page)
        page.screenshot(path=str(screenshot), full_page=True)
        elements = _collect_elements(page, route, screenshot)

        recovery_keywords = ["reset", "recover", "recovery", "forgot", "email", "password"]
        changed_url = after_url != before_url
        changed_text = after_text != before_text
        has_recovery_ui = any(keyword in after_text.lower() for keyword in recovery_keywords)
        started_recovery = changed_url or (changed_text and has_recovery_ui)

        elements.append(
            UIElement(
                page_url=route,
                component_type="navigation_item",
                component_selector="text=Forgot your password?",
                actual_text_content="Forgot password click started recovery" if started_recovery else "Forgot password click did not change URL or visible recovery UI",
                screenshot_path=str(screenshot),
                retrieved_at=utc_now(),
                metadata={
                    "interaction": "click",
                    "before_url": before_url,
                    "after_url": after_url,
                    "changed_url": changed_url,
                    "changed_text": changed_text,
                    "has_recovery_ui": has_recovery_ui,
                    "started_recovery": started_recovery,
                },
            )
        )
        return RouteCapture(
            page_url=route,
            status="captured",
            final_url=after_url,
            screenshot_path=str(screenshot),
            retrieved_at=utc_now(),
            elements=elements,
            metadata={
                "before_url": before_url,
                "after_url": after_url,
                "changed_url": changed_url,
                "changed_text": changed_text,
                "has_recovery_ui": has_recovery_ui,
                "started_recovery": started_recovery,
                "element_count": len(elements),
            },
        )
    except Exception as exc:
        return RouteCapture(route, "failed", getattr(page, "url", None), str(screenshot) if screenshot.exists() else None, utc_now(), error=str(exc))


def _visible_page_text(page: Any) -> str:
    try:
        return page.locator("body").inner_text(timeout=3000).strip()
    except Exception:
        return ""


def _collect_elements(page: Any, route: str, screenshot: Path) -> list[UIElement]:
    raw_items = page.evaluate(DOM_COLLECTOR)
    elements: list[UIElement] = []
    for item in raw_items:
        elements.append(
            UIElement(
                page_url=route,
                component_type=item.get("component_type") or "text_block",
                component_selector=item.get("component_selector") or "",
                actual_text_content=item.get("actual_text_content"),
                screenshot_path=str(screenshot),
                retrieved_at=utc_now(),
                metadata={key: value for key, value in item.items() if key not in {"component_type", "component_selector", "actual_text_content"}},
            )
        )
    return elements


def _capture_new_application_modal(page: Any, config: AgentConfig) -> RouteCapture:
    route = "modal:new-application"
    screenshot = config.screenshots_dir / "modal__new-application.png"
    try:
        _click_first(page, ["button:has-text('New Application')", "text=+ New Application", "text=New Application"])
        page.wait_for_timeout(800)
        page.screenshot(path=str(screenshot), full_page=True)
        elements = _collect_elements(page, route, screenshot)
        _close_modal_if_present(page)
        return RouteCapture(route, "captured", page.url, str(screenshot), utc_now(), elements=elements, metadata={"element_count": len(elements)})
    except Exception as exc:
        return RouteCapture(route, "failed", getattr(page, "url", None), str(screenshot) if screenshot.exists() else None, utc_now(), error=str(exc))


def _capture_new_ticket_modal(page: Any, config: AgentConfig) -> RouteCapture:
    route = "modal:new-ticket"
    screenshot = config.screenshots_dir / "modal__new-ticket.png"
    try:
        _click_first(page, ["button:has-text('New Ticket')", "text=+ New Ticket", "text=New Ticket"])
        page.wait_for_timeout(800)
        page.screenshot(path=str(screenshot), full_page=True)
        elements = _collect_elements(page, route, screenshot)
        _close_modal_if_present(page)
        return RouteCapture(route, "captured", page.url, str(screenshot), utc_now(), elements=elements, metadata={"element_count": len(elements)})
    except Exception as exc:
        return RouteCapture(route, "failed", getattr(page, "url", None), str(screenshot) if screenshot.exists() else None, utc_now(), error=str(exc))


def _close_modal_if_present(page: Any) -> None:
    for selector in ["button:has-text('×')", "button[aria-label='Close']", "button:has-text('Close')"]:
        try:
            locator = page.locator(selector).first
            if locator.is_visible(timeout=1000):
                locator.click()
                return
        except Exception:
            pass
