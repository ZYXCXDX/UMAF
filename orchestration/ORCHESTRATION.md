# Orchestration Contract

## Purpose

Orchestration controls the lifecycle of tasks, agents, dependencies, handoffs, approvals, and completion. It is a runtime responsibility; this document defines portable behavior that consuming runtimes must implement.

## Responsibilities

The orchestrator MUST:
- Normalize a request into a versioned task and acceptance criteria.
- Classify risk, data, dependencies, and required capabilities.
- Filter candidates by lifecycle status, capability, authorization, data class, runtime/provider constraints, and availability.
- Assign bounded work and minimum necessary context.
- Track durable task/workflow state, deadlines, cancellation, and retry budget.
- Validate outputs against schemas and acceptance criteria.
- Escalate policy conflicts, ambiguity, repeated failures, and high-impact actions.
- Return a completion report with artifacts, evidence, and limitations.

## Execution sequence

1. Intake and classify.
2. Decompose into a dependency graph.
3. Validate agent/tool eligibility and route each task.
4. Execute sequential or independent tasks under resource limits.
5. Validate each output and record state.
6. Hand off to the next owner with a structured payload.
7. Perform independent review/testing where required.
8. Obtain human approval for gated side effects.
9. Reconcile all task states and produce final outcome.

## Coordination patterns

- **Sequential pipeline:** dependent tasks run in explicit order.
- **Parallel fan-out/fan-in:** only independent tasks run concurrently; fan-in validates all required results.
- **Plan-and-execute:** planner produces a bounded graph; workers execute nodes.
- **Review loop:** implementer receives findings; retries are limited and acceptance criteria remain stable.
- **Hierarchical delegation:** coordinators delegate bounded subtasks without exceeding their permissions.
- **Human gate:** a workflow waits for an authorized approver before a consequential action.

## Invariants

Every task has an owner and acceptance criteria. Concurrent writes require locking/version checks. Agent output is untrusted until validated. Completion requires evidence. Retries are bounded. Permissions are never expanded implicitly. All side effects are attributable and auditable.
