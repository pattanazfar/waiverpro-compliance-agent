# WaiverPro Documentation Compliance Agent

Python agent for checking whether the live WaiverPro provider portal matches the official WaiverPro User Guidelines.

The assignment requires a four-step pipeline:

1. Ingest and parse the official PDF.
2. Extract rendered UI states from the live web application, including authenticated pages.
3. Compare captured UI evidence against guideline expectations.
4. Produce a structured compliance report with citations and screenshots.

This implementation is deliberately conservative. It does not create false mismatch reports when a page, modal, or dependency cannot be captured. Those checks are marked as `needs_review` instead.

## Setup

```powershell
cd F:\CAP

python -m venv .venv

.\.venv\Scripts\Activate.ps1

python -m pip install -r requirements.txt

python -m playwright install chromium
```

Copy `.env.example` to `.env` if you want to override defaults:

```powershell
Copy-Item .env.example .env
```

Default credentials are included because they were provided as part of the assignment:

- Email: `admin@gmail.com`
- Password: `password`

## Run

Default execution:

```powershell
python -m waiverpro_compliance_agent.cli
```

Full execution with explicit inputs:

```powershell
python -m waiverpro_compliance_agent.cli `
  --site-url "https://white-cliff-0bca3ed00.1.azurestaticapps.net/" `
  --email "admin@gmail.com" `
  --password "password" `
  --guidelines-pdf "C:\Users\PATTAN AZFAR\Downloads\WaiverPro-User-Guidelines.pdf"
```

Useful modes:

```powershell
python -m waiverpro_compliance_agent.cli --extract-only

python -m waiverpro_compliance_agent.cli --compare-only

python -m waiverpro_compliance_agent.guide_parser "C:\Users\PATTAN AZFAR\Downloads\WaiverPro-User-Guidelines.pdf"
```

## Outputs

Outputs are written under `outputs/`:

- `outputs/data/ui_state.json` - extracted rendered UI state.
- `outputs/data/comparison_results.json` - canonical comparison records.
- `outputs/data/comparison_results.jsonl` - one canonical record per line.
- `outputs/data/summary.json` - aggregate result counts and failed captures.
- `outputs/compliance_report.md` - human-readable compliance report.
- `outputs/screenshots/*.png` - page and modal screenshots.

## Tool Selection

### Playwright

Used for browser automation, authentication, route traversal, rendered DOM extraction, and screenshot capture.

### Python

Used to implement the compliance agent, guideline parsing pipeline, comparison engine, and reporting workflow.

### JSON / JSONL

Used as structured intermediate formats for extracted UI states, comparison records, and compliance results.

### Markdown Reports

Used to generate human-readable discrepancy reports and compliance summaries.

### Deterministic Rule Engine

Compliance checks are implemented through explicit rules and deterministic comparisons to maximize reproducibility, explainability, and auditability.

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

- `status` - `match`, `mismatch`, or `needs_review`
- `confidence` - high, medium, or low
- `rule_id` - stable rule identifier
- `metadata` - match strategy, capture status, element counts, and diagnostic information

## Covered UI States

### Public Pages

- `/`
- `/login`
- `/privacy`
- `/terms`

### Authenticated Pages

- `/dashboard/my-applications`
- `/dashboard/facilities`
- `/dashboard/action-items`
- `/dashboard/user-management`
- `/dashboard/announcements`
- `/dashboard/faqs`
- `/dashboard/tickets`
- `/dashboard/contact`
- `/dashboard/settings`

### Modal / Panel States

- `modal:new-application`
- `modal:new-ticket`

## False-Report Controls

The largest technical risk in this assignment is incorrectly mapping dynamic UI behavior to documentation requirements. The project reduces that risk through the following guardrails:

- Rendered UI is captured with Playwright after JavaScript execution and network-idle waits.
- Login is performed through the actual `/login` interface using the provided credentials.
- Route failures are recorded with retries and error tracking.
- Missing captures produce `needs_review`, not `mismatch`.
- Confirmed mismatches are only generated after successful route or modal capture.
- Reports cite the exact manual section encoded in the guideline rule.
- Every captured route includes a screenshot path for visual verification.

## Design Trade-offs

The PDF parser extracts guideline text for auditability, but the checkable compliance rules are encoded explicitly in `waiverpro_compliance_agent/rules.py`. This approach is more reliable than attempting to infer all requirements dynamically from arbitrary PDF text and keeps the comparison process explainable.

The comparator currently performs deterministic text matching. The solution follows an agentic workflow of:

```text
Extract → Compare → Report
```

without relying on external LLM services by default. This keeps execution reproducible, transparent, and runnable in local environments. An LLM-based verifier could be added later to review screenshots or explain ambiguous visual discrepancies, but it should not override evidence-based findings without marking confidence appropriately.

## Assumptions

- The live site remains available at `https://white-cliff-0bca3ed00.1.azurestaticapps.net/`.
- The provided credentials remain valid.
- Dashboard routes listed in the official user guide remain accessible after login.
- The supplied user guide is treated as the source of truth for labels, navigation structure, and workflow expectations.

## Known Limitations

- The agent validates text, labels, routes, modal content, and navigation structure, but does not perform pixel-level visual diffing against PDF screenshots.
- Chart validation is limited to expected chart titles and presence checks rather than chart data verification.
- Changes to authentication flows, MFA requirements, permissions, or routing may cause affected checks to be marked as `needs_review`.
- Modal capture may fail if animation timing exceeds configured browser timeouts.

## Future Improvements

- Add OCR or vision-based screenshot review for deeper visual compliance validation.
- Introduce role-based test accounts for broader permission coverage.
- Persist historical compliance reports and detect compliance drift over time.
- Add component-level screenshot capture and validation.
- Introduce optional LLM-assisted review for ambiguous visual discrepancies while preserving evidence-based reporting.