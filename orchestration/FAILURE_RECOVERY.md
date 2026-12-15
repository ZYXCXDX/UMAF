# Failure and Recovery

## Failure taxonomy

| Class | Examples | Default response |
|---|---|---|
| Input/contract | Invalid task, schema mismatch, missing required input | Reject and return validation errors |
| Provider | Outage, rate limit, quota exhaustion, malformed response | Bounded retry or approved fallback |
| Tool | Timeout, permission denied, malformed output | Stop that operation; validate partial side effects |
| Agent output | Incomplete, contradictory, unsafe, or unstructured result | Reject, request bounded correction, or escalate |
| Dependency | Upstream failure, cycle, unavailable artifact | Block dependent tasks |
| Policy | Unauthorized action, data-class mismatch, approval denied | Do not retry; escalate or terminate safely |
| State | Persistence conflict, lost checkpoint, concurrent update | Freeze writes and reconcile state |
| Human gate | Approval rejected or expired | Pause or cancel according to workflow policy |

## Recovery sequence

1. Detect and classify the failure.
2. Capture a sanitized error and correlated trace/task ID.
3. Preserve the last known valid checkpoint and identify completed side effects.
4. Determine idempotency and whether retry is safe.
5. Apply bounded exponential backoff only to transient, retryable faults.
6. Use fallback only if provider, region, capability, and data policy remain valid.
7. Reconcile partial side effects before resuming.
8. Escalate after retry exhaustion or any policy/security failure.
9. Record recovery action and final task state.

## Retry policy

- Schema errors, authorization denials, safety blocks, and human rejection are not automatically retryable.
- Network/transient provider errors may be retried within the task's explicit budget.
- Non-idempotent actions require an idempotency key or manual reconciliation.
- Retry budget must not multiply across nested agents without an overall workflow budget.

## Required recovery record

Store task ID, workflow ID, failure category, sanitized error code, attempt number, checkpoint reference, side effects observed, recovery decision, approver if any, and final state. Never put credentials or sensitive payloads into the log.
