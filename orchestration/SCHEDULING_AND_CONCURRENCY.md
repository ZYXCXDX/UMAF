# Scheduling and Concurrency

## Scheduling inputs

A scheduler may consider priority, deadlines, dependencies, resource/usage limits, agent availability, data classification, tenant quotas, fairness, and workflow criticality. Scheduling never bypasses authorization.

## Default limits

Use conservative deployment defaults: three concurrent workflow tasks, delegation depth two, one active writer per mutable artifact, explicit task deadlines, and bounded retries. Increase limits only after load, isolation, and failure testing.

## Concurrency controls

- Assign one authoritative owner to every mutable artifact.
- Use locks, compare-and-swap, or optimistic version checks for shared state.
- Bound parallel fan-out and nested delegation.
- Detect dependency cycles before execution.
- Define conflict detection and deterministic reconciliation.
- Propagate cancellation to child tasks and tools.

## Deadlines and cancellation

Every task has a deadline or timeout. Cancellation must stop new tool invocations, signal running operations, preserve a checkpoint, and report any irreversible side effects that already occurred. A cancellation request is not proof that an external operation was cancelled.

## Fairness and starvation

Use queue aging and per-tenant quotas where workloads compete. Prevent repeated low-priority starvation without allowing priority escalation to bypass risk policy.

## Operational evidence

Record queue time, execution time, concurrency level, dependency wait time, retry count, cancellation propagation, lock contention, and conflict resolution.
