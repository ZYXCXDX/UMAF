# Failure and Recovery

## Failure classes
- Input validation failure.
- Model/provider unavailable or rate limited.
- Tool timeout or tool error.
- Invalid or incomplete agent output.
- Dependency failure.
- Policy or permission denial.
- State persistence failure.
- Conflicting concurrent updates.
- Human approval timeout or rejection.

## Recovery sequence
1. Classify the failure and determine whether work may safely continue.
2. Preserve the last known valid state.
3. Check whether the operation is idempotent before retrying.
4. Apply bounded retry with backoff only for transient failures.
5. Use an approved fallback only when policy and data constraints remain satisfied.
6. Escalate after retry budget exhaustion or on security/policy failures.
7. Record the outcome and recovery action.

## Never retry blindly
Do not automatically replay financial, destructive, externally visible, or non-idempotent actions. Require idempotency keys, reconciliation, or human approval.

## Recovery record
Capture task ID, failure category, sanitized error code, attempt count, last valid checkpoint, recovery action, and final state.
