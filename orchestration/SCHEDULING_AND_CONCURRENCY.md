# Scheduling and Concurrency

## Scheduling considerations
A scheduler may consider priority, deadlines, dependencies, resource limits, quotas, agent availability, data classification, and fairness. Scheduling policy must not bypass authorization checks.

## Concurrency controls
- Assign one authoritative owner for each mutable artifact or use explicit locking/version checks.
- Bound parallel fan-out and nested delegation.
- Avoid circular dependencies and unbounded agent loops.
- Use optimistic concurrency or serialization for shared state.
- Define conflict detection and reconciliation behavior.

## Deadlines and cancellation
Use explicit task deadlines and cancellation propagation. Agents and tools SHOULD support cooperative cancellation. A cancelled task must not leave untracked side effects.

## Fairness and starvation
Define queue aging, priority ceilings, per-tenant quotas, and starvation monitoring where workloads compete.

## Operational evidence
Record queue time, execution time, retry count, concurrency level, dependency wait time, and cancellation outcome.
