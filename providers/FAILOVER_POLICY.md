# Provider Failover Policy

## Purpose

Failover preserves task continuity during eligible provider failures. It must never bypass data policy, permissions, capability requirements, or approval gates.

## Preconditions

A fallback deployment must be pre-approved for the same data class, region, retention/training terms, required modalities, output schema, tool semantics, and task class. Credentials must already be provisioned through an approved secret manager.

## Eligible triggers

- Confirmed provider outage or service-unavailable response.
- Rate limit or quota exhaustion when retry budget is exhausted.
- Repeated transient timeout within the workflow's policy.
- Required capability is temporarily unavailable.

Do not fail over for authentication failure, policy refusal, invalid input, schema violation, or permission denial without first resolving the underlying issue.

## Failover procedure

1. Classify the failure and determine whether the request was accepted.
2. Check for partial outputs or side effects.
3. Decide whether retry is safe and idempotent.
4. Validate fallback eligibility against provider, region, data, and capability policy.
5. Record the selected fallback and reason.
6. Resume from the last valid checkpoint with minimum necessary context.
7. Validate outputs again; do not assume model equivalence.
8. Report deployment change, capability differences, and task impact.

## Prohibitions

Do not fail over solely because another key exists. Never route restricted data to an unapproved provider or region. Do not change user credential priorities, rotate, disable, or select account keys without explicit authorization.

## Audit

Record task/trace ID, original and fallback deployment IDs, error category, attempt count, policy version, approval reference where needed, and final result. Never log credential values.
