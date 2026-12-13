# Task Routing

## Routing inputs
A router MAY consider task type, required capabilities, skill availability, data classification, permission profile, provider/model availability, latency, cost, reliability, and workload.

## Hard constraints before optimization
The router MUST exclude agents that lack required authorization, cannot meet data handling constraints, do not support required contracts, are unavailable, or have failed mandatory validation for the task class.

Only eligible agents may be ranked by soft preferences such as cost or latency.

## Fallback
Define explicit fallback candidates and maximum route attempts. Provider fallback MUST preserve data-handling requirements and must not silently broaden access.

## Audit record
Record task ID, routing policy version, candidate eligibility decisions, selected agent, fallback events, and policy reason codes. Avoid secrets and unnecessary prompt content.
