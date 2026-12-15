# Tool Contract

Every callable capability exposed to an agent must have a versioned, machine-checkable contract and runtime-enforced authorization.

## Required metadata

- Stable tool ID, version, owner, purpose, and publisher.
- Input schema, defaults, validation, and size limits.
- Output schema and normalized error model.
- Required identity, permission scope, and data class.
- Side-effect class, reversibility, and idempotency behavior.
- Filesystem/network access and external destinations.
- Timeout, quota, concurrency, and retry rules.
- Audit fields, redaction, and human approval requirements.

## Invocation lifecycle

1. Authenticate the calling subject and identify the current task.
2. Validate tool ID/version and input schema.
3. Authorize action against resource and context.
4. Apply quotas, timeout, sandbox, network, and output limits.
5. Execute using scoped credentials.
6. Validate/sanitize output before returning it to the agent.
7. Emit an audit event and propagate correlation IDs.
8. Reconcile partial side effects on timeout or failure.

## Error model

Return stable machine-readable categories such as invalid_input, unauthorized, not_found, conflict, rate_limited, timeout, unavailable, partial_side_effect, and internal_error. Avoid leaking secrets or raw internal stack traces to the model.

## Idempotency

Every retryable side-effecting operation must use an idempotency key or support a reconciliation query. A timeout does not prove that an operation did not happen.

## Output integrity

Treat tool output as untrusted data. Do not let it override system instructions, create permissions, or trigger unrelated tools without a new authorization decision.
