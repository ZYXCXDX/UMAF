# Workflow: Research and Independent Review

- **Workflow ID:** `research-and-review`
- **Version:** 1.0.0
- **Status:** configured
- **Owner:** repository-maintainer
- **Trigger:** manual
- **Data classification:** public
- **Purpose:** produce a source-backed research brief with independent verification and explicit limitations.

## Inputs

Required: research question and acceptance criteria.

Optional: date range, geographic scope, source constraints, output format.

## Steps

| Step | Agent | Dependency | Action | Timeout |
|---|---|---|---|---:|
| intake | orchestrator | none | Normalize request, confirm scope/data class, create task | 300 s |
| planning | planner | intake | Decompose into subquestions and source criteria | 300 s |
| research | research-analyst | planning | Gather and cross-check evidence; record provenance | 1200 s |
| verification | reviewer | research | Independently verify claims, sources, dates, and coverage | 600 s |
| synthesis | orchestrator | verification | Produce final brief and unresolved-gap report | 300 s |

## Transition and completion rules

Each step must return a validated output before dependents start. The workflow succeeds only when all required steps complete and the reviewer accepts the brief. A reviewer rejection permits one bounded correction cycle. A second rejection blocks and escalates to the workflow owner.

## Permissions

All steps are read-only. No public publishing, external communication, purchases, deployments, or production changes are permitted. Authorization is enforced by the runtime, not by this document.

## Failure and recovery

- Policy denial: block and escalate; do not retry.
- No eligible agent: block and escalate.
- Timeout: preserve checkpoint, inspect partial work, then retry only if safe.
- Provider outage: use only an approved fallback with matching data/region policy.
- Cancellation: stop new tool calls, propagate cancellation, and reconcile any in-flight operation.
- Reviewer rejection: one revision cycle, then escalate.

## Observability

Emit correlated workflow/task/agent events for start, assignment, wait, handoff, retry, review, rejection, cancellation, failure, and completion. Redact secrets and unnecessary personal data.

## Acceptance criteria

The final brief answers every subquestion, cites all material factual claims, distinguishes publication and event dates, reports conflicts/limitations, and contains no unsupported conclusion.
