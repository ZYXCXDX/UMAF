# Handoff H-2026-001: Research Evidence to Independent Review

- **Schema version:** 1.0.0
- **Handoff ID:** `H-2026-001`
- **Task ID:** `T-2026-001`
- **Workflow ID:** `research-and-review`
- **From agent:** `research-analyst`
- **To agent:** `reviewer`
- **Created at:** `2026-12-16T00:00:00Z`
- **Expires at:** `2026-12-17T00:00:00Z`
- **Data classification:** public
- **Status:** pending

## Objective

Independently verify the research brief before final synthesis. Confirm claim-to-source traceability, source authority, publication/event date distinction, coverage, and visible uncertainty.

## Completed work

- Research question normalized into bounded subquestions.
- Primary and secondary sources collected with title, publisher, URL, and dates.
- Material facts cross-checked where independent sources were available.
- Conflicting evidence and source limitations recorded.
- Draft research brief prepared for review.

## Artifacts

| Artifact | Reference | Validation status |
|---|---|---|
| Research brief | `artifacts/research-brief.md` | Draft; awaiting reviewer |
| Evidence register | `artifacts/evidence-register.csv` | Sources and dates recorded |
| Research trace | `traces/T-2026-001.json` | Sanitized metadata available |

## Decisions and assumptions

- Only public sources were used.
- Publication dates and event/data dates are recorded separately.
- No external side effect is part of this workflow.

## Open questions

- Confirm whether each material claim is supported by the linked source.
- Identify any material source conflict or missing corroboration.

## Risks

- Some sources may be secondary and should not be treated as authoritative for official actions.
- Source availability may change after retrieval.

## Required next action

Review every acceptance criterion, return findings with source-level references, and either accept the brief or reject it with bounded corrections.

## Acceptance criteria

- [ ] Every material claim has a supporting source.
- [ ] Source title, publisher, URL, and relevant dates are present.
- [ ] Publication date is not confused with event/data date.
- [ ] Conflicts and limitations are explicit.
- [ ] No unsupported conclusion is presented as fact.

## Receiver acknowledgement

The receiving runtime must record accepted/rejected status and reason before changing task ownership. This document is a complete worked handoff record; create a new uniquely identified record for each real task.
