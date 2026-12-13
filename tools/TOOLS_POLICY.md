# Tool Governance Policy

## Tool definition
Every tool SHOULD declare a stable ID, purpose, owner, input schema, output schema, side-effect classification, permission requirements, timeout, retry behavior, and audit behavior.

## Risk classes
- **T0 — Read-only:** retrieve non-sensitive information.
- **T1 — Bounded write:** modify an explicitly scoped workspace resource.
- **T2 — External side effect:** send, publish, deploy, purchase, or change an external system.
- **T3 — High impact:** destructive, financial, security-sensitive, or difficult-to-reverse operations.

Risk class is contextual. A read operation on restricted data may still be high risk.

## Execution requirements
Validate arguments, authorize the subject and resource, enforce quotas/timeouts, sanitize outputs, and log a safe event. Use idempotency controls for retryable side effects.

## Human approval
T2 and T3 actions SHOULD require an explicit approval policy; T3 actions generally require human approval and independent verification.

## Tool lifecycle
Review, test, approve, register, monitor, rotate credentials, suspend, and retire. Reassess after tool version or permission changes.
