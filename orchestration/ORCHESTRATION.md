# Orchestration

## Responsibilities
The orchestrator owns task decomposition, assignment, dependency tracking, handoff coordination, completion checks, and escalation. It should not silently expand the permissions of worker agents.

## Assignment considerations
Consider task type, required capability, runtime compatibility, current workload, data access, risk, cost, latency, and availability. Use deterministic policy where possible and record the reason for consequential assignments.

## Coordination patterns
- **Sequential:** one agent's output becomes the next agent's input.
- **Parallel fan-out:** independent subtasks execute concurrently.
- **Review loop:** work returns to an implementer after findings.
- **Hierarchical:** a coordinator delegates to sub-coordinators.
- **Human approval gate:** execution pauses until an authorized person approves.

## Completion
A task is complete only when its acceptance criteria are satisfied or an authorized human accepts a documented exception. Model confidence alone is not sufficient evidence of completion.

## Failure handling
Use bounded retries, explicit timeouts, idempotency where possible, and escalation. Avoid infinite agent-to-agent loops.
