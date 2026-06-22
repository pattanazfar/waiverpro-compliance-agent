from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from typing import Any


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class GuidelineRule:
    rule_id: str
    page_url: str
    component_type: str
    expected_text_content: str | None
    guideline_reference: str
    match_strategy: str = "contains"
    required: bool = True
    notes: str | None = None


@dataclass
class UIElement:
    page_url: str
    component_type: str
    component_selector: str
    actual_text_content: str | None
    expected_text_content: str | None = None
    guideline_reference: str | None = None
    discrepancy_flag: bool = False
    discrepancy_reason: str | None = None
    screenshot_path: str | None = None
    retrieved_at: str = field(default_factory=utc_now)
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass
class RouteCapture:
    page_url: str
    status: str
    final_url: str | None
    screenshot_path: str | None
    retrieved_at: str
    error: str | None = None
    elements: list[UIElement] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass
class ComparisonRecord:
    page_url: str
    component_type: str
    component_selector: str | None
    actual_text_content: str | None
    expected_text_content: str | None
    guideline_reference: str
    discrepancy_flag: bool
    discrepancy_reason: str
    screenshot_path: str | None
    retrieved_at: str
    status: str
    confidence: str
    rule_id: str
    metadata: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
