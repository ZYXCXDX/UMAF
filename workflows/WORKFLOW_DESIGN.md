# Workflow Design

## Workflow contract
A workflow SHOULD define identifier, version, purpose, trigger, inputs, outputs, steps, dependencies, branching, timeouts, retries, approvals, error paths, and completion criteria.

## Design guidance
- Prefer small, observable steps.
- Make retries bounded and operations idempotent where possible.
- Separate planning from execution for high-impact tasks.
- Include explicit human approval gates.
- Define compensation or rollback for reversible side effects.
- Record state transitions and artifact references.

## Workflow states
Draft, validated, ready, running, waiting, blocked, failed, completed, cancelled, and archived.

## Portability
Represent the conceptual workflow independently of a specific engine. Provide engine-specific adapters separately.
