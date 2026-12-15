# Provider and Model Routing Policy

## Objective

Select an eligible provider/model deployment that satisfies hard constraints before optimizing quality, cost, latency, availability, or throughput.

## Hard constraints

Check:
- Input/output modality and required content type.
- Context and output limits with safety margin.
- Required tool/function semantics and structured output.
- Data classification, approved provider, region, retention, and training terms.
- Safety/refusal requirements and contractual restrictions.
- Budget ceiling and runtime compatibility.
- Provider health and quota availability.

A candidate failing any hard constraint is excluded; do not trade security or data handling for cost or speed.

## Soft ranking

Rank remaining deployments using task-class evaluation results first, then operational latency/availability/cost and workload constraints. Weights must be documented per workflow class. A generic model leaderboard is not a routing policy.

## Capability-aware routing

Use simple deployments for tasks whose acceptance criteria they can reliably meet; use stronger capabilities only when the task requires them. Verify the selected deployment against evaluation history and current availability.

## Fallback

Fallback candidates must meet the same hard constraints and be declared in policy. The fallback deployment and reason must be recorded. If no eligible candidate remains, block and escalate.

## Credentials

Keep credentials in a secret manager or environment. Credentials are not routing signals and their availability does not imply authorization to use them.
