# UMAF Reference Architecture

## Architectural layers

1. **Governed request intake:** authenticate the requester, classify data, establish intent, constraints, and acceptance criteria.
2. **Agent catalog:** resolve stable agent identities, roles, capabilities, skills, provider constraints, and permission profiles.
3. **Orchestration plane:** create task graphs, select eligible agents, manage dependencies, deadlines, retries, cancellation, and handoffs.
4. **Execution plane:** run agents through an approved runtime with scoped context, tools, resource limits, and model/provider access.
5. **Context and memory plane:** retrieve only authorized information, preserve provenance, and govern retention and deletion.
6. **Integration plane:** connect providers, tools, MCP servers, storage, and external systems through adapters.
7. **Assurance plane:** enforce policy, approval gates, observability, audit, evaluation, testing, incident response, and change control.

## Logical execution path

A request is authenticated and classified. Intake creates a versioned task with input provenance and measurable acceptance criteria. The orchestrator filters agents by hard eligibility conditions before ranking candidates by quality, latency, cost, or availability. The selected agent receives only required context and scoped capabilities. Outputs are validated against contracts. A handoff transfers ownership when another agent must continue. The workflow completes only when acceptance evidence is recorded or an authorized human approves a documented exception.

## Trust boundaries

Treat requester input, retrieved documents, model output, memory, tools, MCP servers, provider APIs, and downstream systems as separate trust domains. Data crossing a boundary must be classified, minimized, validated, and authorized. Tool output cannot override system instructions or create new permissions.

## Control plane versus execution plane

The control plane owns identity, registry, routing, authorization decisions, state transitions, policy, and audit. The execution plane performs model inference and tool operations. Do not collapse policy evaluation into an LLM prompt.

## Deployment patterns

UMAF may be implemented in a single-process runtime, distributed orchestrator, workflow engine, or custom agent host. Each design must preserve task identity, state consistency, scoped authorization, idempotent side effects, audit correlation, and safe cancellation.

## Failure containment

Provider outages, malformed output, tool failures, stale memory, and task timeouts must be isolated to the smallest affected task or agent. Never recover by silently relaxing data policy or permissions.
