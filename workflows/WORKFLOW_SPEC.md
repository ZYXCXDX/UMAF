# Workflow Specification

## Purpose
A workflow describes a controlled sequence of tasks, decisions, handoffs, and approvals.

## Required metadata
- Stable workflow ID and version.
- Purpose, owner, and lifecycle status.
- Trigger and preconditions.
- Inputs and outputs.
- Steps and transition conditions.
- Roles/agents allowed at each step.
- Permission and approval requirements.
- Timeout, retry, cancellation, and compensation behavior.
- Success, failure, and partial-completion criteria.

## State model
A workflow SHOULD distinguish draft, ready, running, waiting, blocked, succeeded, failed, cancelled, and compensated states. Transitions must be explicit and auditable.

## Design rules
- Prefer deterministic transitions for high-impact operations.
- Bound loops, retries, concurrency, and execution duration.
- Model human approval as a first-class state.
- Make side effects idempotent or provide reconciliation/compensation.
- Preserve provenance across handoffs.
- Never interpret model-generated text as authorization.

## Versioning
Version workflow definitions independently from runtime deployments. Changes to state transitions or output contracts require migration notes.
