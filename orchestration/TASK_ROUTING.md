# Task Routing Procedure and Decision Table

This document is the operational procedure for implementing the policy in [ROUTING.md](ROUTING.md).

## Input normalization

Extract task class, objective, expected artifact, capabilities, data class, risk level, deadline, required modality, tool actions, and approval requirements. Reject the task if mandatory information or valid acceptance criteria are missing.

## Hard-filter decision table

| Condition | Pass rule | Failure result |
|---|---|---|
| Lifecycle | Agent is validated or available | Exclude candidate |
| Capability | All mandatory capabilities are declared and task-class evaluation passes | Exclude candidate |
| Data | Agent/provider/runtime approved for the task data class and region | Exclude candidate |
| Permission | Every required tool/action is allowed by the assigned profile | Exclude candidate |
| Contract | Input/output schemas are supported | Exclude candidate |
| Runtime | Required context, tool, modality, and state features exist | Exclude candidate |
| Capacity | Concurrency and quota limits permit assignment | Queue or exclude temporarily |

If no candidate passes, set the task to blocked and request human intervention. Never relax a hard rule automatically.

## Ranking and tie-breaks

Rank remaining candidates using task-specific measured quality first, then policy-approved latency/cost/reliability/queue factors. Define a deterministic tie-break such as stable agent ID. Do not use a global model leaderboard as a substitute for task-class evaluation.

## Assignment transaction

Persist the selected agent, task version, policy version, permission snapshot/reference, deadline, and routing rationale before dispatch. Prevent duplicate assignment with an atomic state transition or version check.

## Monitoring and re-routing

Re-route only when the current owner is suspended/unavailable, a retry budget is exhausted, a required capability is lost, or an operator intervenes. Check whether partial work/side effects exist before moving ownership. Record the old owner, new owner, reason, and checkpoint.
