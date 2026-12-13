# Provider and Model Routing Policy

## Routing objectives
Choose an eligible deployment that satisfies hard constraints before optimizing cost, latency, quality, availability, or throughput.

## Hard constraints
Check modality, context needs, structured-output requirements, data residency, provider approval, safety policy, tool support, and budget ceilings.

## Soft preferences
Use task-specific evaluation results, latency targets, cost limits, availability, and workload balancing. Do not use a single generic model ranking for all task classes.

## Fallback
Fallback candidates must be approved for the same data classification and capability requirements. Track the selected and fallback deployment, reason, and observed outcome.

## API keys and credentials
Store credentials outside repository files. Use separate scoped credentials when feasible. Never rotate, disable, or select a user's key without explicit authorization and an approved workflow.
