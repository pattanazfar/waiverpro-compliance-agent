# Assumptions and Limitations

## Assumptions

- The live site remains available at `https://white-cliff-0bca3ed00.1.azurestaticapps.net/`.
- The provided credentials remain valid.
- The dashboard routes listed in the official manual are directly navigable after login.
- The manual text supplied in June 2026 is the source of truth for labels, statuses, and navigation names.

## Known Limitations

- The agent checks text, labels, route availability, and modal content. It does not yet do pixel-level visual diffing against PDF figures.
- Chart correctness is checked through expected chart titles, not through chart data values.
- If the live application changes authentication behavior, MFA, routing, or role permissions, affected routes will become `needs_review`.
- If a modal opens with animated delays longer than the configured timeout, the modal capture can fail and will be reported as `needs_review`.

## Extension Ideas

- Add OCR or screenshot-level LLM review for visual alignment and missing icons.
- Add role-based test accounts for broader permission coverage.
- Persist historical reports and compare compliance drift over time.
- Add component-level screenshots for each matched selector.
