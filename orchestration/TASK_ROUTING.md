# Task Routing

## Routing inputs
- Task category and complexity
- Required capabilities and skills
- Data classification
- Tool and permission requirements
- Provider/runtime compatibility
- Availability and workload
- Cost, latency, and reliability constraints
- Human approval requirements

## Routing procedure
1. Validate the task specification.
2. Identify required capabilities.
3. Filter agents by eligibility and permissions.
4. Rank eligible agents using documented policy.
5. Assign the task and record the routing rationale.
6. Monitor progress, timeout, and escalation conditions.

## Safety
Do not route restricted data to an agent or provider that is not approved for that data class. Do not treat model selection as an authorization decision.
