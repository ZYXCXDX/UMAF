# Workflow Design Guide

## Design for bounded responsibility

Create small steps with one owner and an observable output. Avoid giving a single agent broad responsibility for planning, implementation, approval, and release when the workflow has meaningful risk.

## Dependency design

Use explicit `depends_on` relationships. Validate that every referenced step exists, no step depends on itself, and the graph is acyclic. Parallelize only independent tasks and protect shared writes.

## Approval design

Put approval gates immediately before consequential side effects. The approval record must identify the approver, exact action, target resource, data, time window, and configuration/version approved. Changes after approval invalidate it.

## Retry and compensation

Retry only transient failures and keep an overall workflow retry budget. Use idempotency keys for external side effects. Where reversal is not possible, define reconciliation and escalation rather than pretending compensation is guaranteed.

## State persistence

Persist workflow version, step states, input/output artifact references, owner, attempt number, deadline, and trace ID. Use atomic state transitions or optimistic concurrency to prevent duplicate execution.

## Observability

Emit lifecycle events for workflow start, assignment, wait, approval, handoff, retry, failure, cancellation, compensation, and completion. Redact data and record policy decisions.

## Review checklist

A workflow is ready when its graph validates, all steps have owners/outputs/acceptance checks, permissions are least-privilege, failure/approval paths are tested, cancellation is defined, and operational ownership exists.
