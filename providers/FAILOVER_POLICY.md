# Provider Failover Policy

## Preconditions
A fallback provider may be used only when it is approved for the task's data classification, region, policy requirements, and required capabilities.

## Trigger examples
- Provider outage
- Rate limit or quota exhaustion
- Timeout or repeated transient failure
- Required capability unavailable

## Procedure
1. Classify the failure and determine whether retry is safe.
2. Check task idempotency and whether partial side effects occurred.
3. Verify fallback eligibility and data handling constraints.
4. Record the routing decision.
5. Resume with the minimum necessary context.
6. Report provider changes and any capability differences.

## Prohibitions
Do not fail over solely because another credential exists. Never bypass policy, safety, privacy, or regional constraints to continue a task.
