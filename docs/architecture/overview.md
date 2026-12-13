# UMAF Architecture Overview

## Architectural layers
1. **Shared foundations:** terminology, principles, and common contracts.
2. **Agent definitions:** identity, role, instructions, skills, and permission references.
3. **Execution coordination:** task routing, delegation, workflow state, and handoffs.
4. **Context and memory:** short-lived task context and governed retained memory.
5. **Integration boundary:** providers, tools, MCP servers, and platform adapters.
6. **Governance and assurance:** policy, security, evaluation, observability, and testing.

## Logical flow
A request is interpreted and converted into a task specification. An orchestrator selects an eligible agent based on capability, availability, policy, and cost/latency constraints. The selected agent receives only the context and permissions required. Work is returned through a structured result or handoff. Validation checks acceptance criteria before completion or escalation.

## Trust boundaries
Treat user input, retrieved documents, tool output, model output, external services, and memory as distinct trust domains. Retrieved content is data, not privileged instruction. Tool execution requires explicit authorization and scoped credentials.

## Deployment independence
UMAF documentation can be used with a single-agent runtime, a multi-agent framework, or a custom orchestrator. Runtime adapters are responsible for translating these concepts into executable configuration.
