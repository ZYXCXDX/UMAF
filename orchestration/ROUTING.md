# Task Routing Policy

## Eligibility before optimization

A router MUST filter out any agent that is draft, configured but unvalidated, suspended, retired, unavailable, insufficiently capable, unauthorized for the requested operation, incompatible with the data classification, incompatible with the required contract, or outside provider/region restrictions.

Only eligible candidates may be ranked.

## Routing dimensions

Hard constraints include required capability, tool permission, input/output compatibility, data class, region, runtime compatibility, approval requirement, and workload eligibility.

Soft preferences may include evaluation score for the task class, latency, cost, availability, queue wait, specialization, and prior reliability.

## Selection algorithm

1. Parse task objective, required capabilities, data class, and risk.
2. Resolve the current policy version and candidate registry.
3. Filter candidates using all hard constraints.
4. If no candidate remains, block and escalate; do not weaken constraints.
5. Rank eligible agents using a documented weighted policy or deterministic preference order.
6. Assign one owner; create subtasks only where dependencies justify delegation.
7. Record selected agent, excluded candidates with reason codes, policy version, and fallback choices.
8. Monitor timeouts, task state, and quality signals.

## Fallback

Agent fallback and provider fallback are separate decisions. Fallback must preserve data restrictions, permission scope, output contract, and approval requirements. Any change in provider/model or agent identity must be visible in the trace.

## Audit

Record task ID, registry version, routing policy version, candidates considered, hard-filter outcomes, selected agent, ranking factors, fallback event, and final outcome. Store safe metadata; avoid secrets and unnecessary prompt content.
