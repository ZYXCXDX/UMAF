# Workflow Specification

## Purpose

A workflow is a versioned state machine that coordinates tasks, agents, tools, dependencies, and approval decisions. The canonical YAML definition is validated against `schemas/workflow.schema.json`.

## Required metadata

A workflow must define stable ID, version, purpose, lifecycle status, trigger, inputs/outputs, ordered steps, dependencies, allowed agent roles/IDs, timeouts, approval conditions, retry limits, failure behavior, and completion criteria.

## Step definition

Each step declares a stable ID, owner agent or role, dependencies, expected output, timeout, retry policy, permission/approval requirement, and validation. Steps may run in parallel only when their dependencies and resource writes are independent.

## State model

Draft, ready, running, waiting, blocked, succeeded, failed, cancelled, and compensated. Transitions must be explicit, durable, and auditable.

## Required behavior

- Validate the workflow graph before execution and reject dependency cycles.
- Enforce permissions outside the model.
- Bound concurrency, delegation depth, duration, and retries.
- Model human approval as a first-class waiting state.
- Use idempotency or reconciliation for external side effects.
- Propagate cancellation to child tasks and tools.
- Preserve provenance and task ownership across handoffs.

## Completion

The workflow succeeds only when all required steps finish and acceptance criteria pass. Partial completion must be represented explicitly. A model's statement that work is complete is not sufficient evidence.
