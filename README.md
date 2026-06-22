# WaiverPro Documentation Compliance Agent

Python agent for checking whether the live WaiverPro provider portal matches the official WaiverPro User Guidelines.

The assignment asks for a four-step pipeline:

1. Ingest and parse the official PDF.
2. Extract rendered UI states from the live web app, including authenticated pages.
3. Compare captured UI evidence against guideline expectations.
4. Produce a structured report with citations and screenshots.

This implementation is deliberately conservative: it does not create false mismatch reports when a page, modal, or dependency could not be captured. Those checks are marked `needs_review` instead.

## Setup

```powershell
cd F:\CAP
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m playwright install chromium
```

Copy `.env.example` to `.env` if you want to override defaults.

```powershell
Copy-Item .env.example .env
```

Default credentials are included because the assignment provides them:

- Email: `admin@gmail.com`
- Password: `password`

## Run

```powershell
python -m waiverpro_compliance_agent.cli
```

Useful modes:

```powershell
python -m waiverpro_compliance_agent.cli --extract-only
python -m waiverpro_compliance_agent.cli --compare-only
python -m waiverpro_compliance_agent.guide_parser "C:\Users\PATTAN AZFAR\Downloads\WaiverPro-User-Guidelines.pdf"
```

Outputs are written under `outputs/`:

- `outputs/data/ui_state.json` - extracted rendered UI state.
- `outputs/data/comparison_results.json` - canonical comparison records.
- `outputs/data/comparison_results.jsonl` - one canonical record per line.
- `outputs/data/summary.json` - aggregate result counts and failed captures.
- `outputs/compliance_report.md` - human-readable report.
- `outputs/screenshots/*.png` - page and modal screenshots.

## Canonical Data Structure

Each comparison record supports the assignment-required fields:

- `page_url`
- `component_type`
- `component_selector`
- `actual_text_content`
- `expected_text_content`
- `guideline_reference`
- `discrepancy_flag`
- `discrepancy_reason`
- `screenshot_path`
- `retrieved_at`

Additional fields:

- `status`: `match`, `mismatch`, or `needs_review`.
- `confidence`: high/medium/low.
- `rule_id`: stable rule identifier.
- `metadata`: match strategy, capture status, element counts, and other diagnostics.

## Covered UI States

Public pages:

- `/`
- `/login`
- `/privacy`
- `/terms`

Authenticated pages:

- `/dashboard/my-applications`
- `/dashboard/facilities`
- `/dashboard/action-items`
- `/dashboard/user-management`
- `/dashboard/announcements`
- `/dashboard/faqs`
- `/dashboard/tickets`
- `/dashboard/contact`
- `/dashboard/settings`

Modal/panel states:

- `modal:new-application`
- `modal:new-ticket`

## False-Report Controls

The most important technical risk in this assignment is incorrectly mapping dynamic UI to documentation rules. This project handles that risk with these guardrails:

- Rendered UI is captured with Playwright after JavaScript execution and network-idle waits.
- Login is performed through the actual `/login` UI using the assignment credentials.
- Route failures are recorded with errors and retries.
- Missing captures produce `needs_review`, not `mismatch`.
- Confirmed mismatches are only created after a route or modal was successfully captured.
- Reports cite the exact manual section encoded in the guideline rule.
- Every captured route has a screenshot path for visual review.

## Design Trade-offs

The PDF parser extracts guideline text for auditability, but the checkable rules are encoded explicitly in `waiverpro_compliance_agent/rules.py`. This is more reliable than trying to infer all checkable requirements from arbitrary PDF text at runtime, and it keeps the comparison explainable.

The comparator currently performs deterministic text matching. It is structured as an agentic loop of extract -> compare -> report, but avoids calling an external LLM by default so it can run locally and reproducibly. An LLM verifier can be added later to review screenshots or explain ambiguous visual mismatches, but it should not override evidence without marking low confidence.
