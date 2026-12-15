# Task T-2026-001: Produce a Source-Backed Research Brief

- **Schema version:** 1.0.0
- **Task ID:** `T-2026-001`
- **Workflow ID:** `research-and-review`
- **Title:** Produce a source-backed research brief
- **Status:** ready
- **Priority:** normal
- **Requester:** workflow-owner
- **Owner agent:** `planner`
- **Data classification:** public
- **Created at:** `2026-12-16T00:00:00Z`
- **Maximum attempts:** 2

## Objective

Produce a concise research brief that answers the request using authoritative, current, and traceable evidence.

## Context and constraints

- Use only public or explicitly approved sources.
- Record both source publication date and event/data date where relevant.
- Distinguish fact, inference, estimate, and unknown.
- Do not execute external side effects or store credentials.
- Preserve unresolved conflicts rather than silently choosing a convenient source.

## Inputs

- Research question and intended use.
- Scope, geography, and date range.
- Source constraints and required coverage.
- Acceptance criteria and output format.

## Acceptance criteria

- [ ] Each requested subquestion is answered or marked unresolved.
- [ ] Every material factual claim links to a source that supports it.
- [ ] Source title, publisher, URL, and publication/event dates are recorded.
- [ ] Conflicting evidence and limitations are visible.
- [ ] No unsupported claim is presented as confirmed fact.

## Dependencies

None. The task may be decomposed into source discovery and evidence verification after the planner confirms scope.

## Permissions and approvals

Read-only retrieval from approved public sources. No write, publish, deployment, payment, or external communication permission is granted.

## Failure and recovery

Invalid or ambiguous inputs return to intake. Transient retrieval failures may be retried within the workflow budget. Permission denial or data-policy conflict blocks the task and escalates. Never blindly retry a non-idempotent side effect.

## Deliverables

A research brief, evidence register, and review findings with traceable source references. This is a complete task record to demonstrate the contract; issue a new task ID for each actual execution.
