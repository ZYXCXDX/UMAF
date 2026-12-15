# Interoperability Model

## Goal

UMAF makes concepts transferable across agent runtimes without assuming identical file discovery, tool semantics, provider behavior, or memory systems.

## Interoperability surfaces

| Surface | Portable contract | Runtime-specific mapping |
|---|---|---|
| Instructions | Scope, priority, normative policy | Native file names, imports, precedence |
| Agent identity | ID, purpose, roles, capabilities | Native agent/subagent definition |
| Skills | Name, description, procedure, resources | Discovery folder, invocation, metadata support |
| Tools | ID, schema, permissions, side effects | Function calling, MCP, native tools |
| Context | Inputs, provenance, classification | Context window, retrieval, import syntax |
| Memory | Namespace, lifecycle, retention | Vector/SQL/filesystem store, retrieval API |
| Orchestration | Tasks, state, dependencies, handoffs | Workflow engine, agent graph, queue |
| Providers | Model ID, capabilities, routing constraints | API request/response and endpoint mapping |
| Evaluation | Dataset, rubric, evidence, thresholds | Runtime test harness and metric collection |
| Governance | Authorization, approval, audit, data policy | Native policy, sandbox, IAM, secret manager |

## Translation requirements

1. Preserve the semantic intent of a contract.
2. Map unsupported concepts explicitly.
3. Never silently remove permission, approval, data, retention, or validation constraints.
4. Keep vendor-specific syntax inside adapters.
5. Record target platform, exact version, and verification evidence.
6. Validate behavior, not just syntax or successful connection.

## Lossy mappings

When a runtime cannot represent a field, the adapter must select one of three outcomes: implement enforcement in a trusted external service, safely degrade with explicit human approval and documented residual risk, or reject the workflow. It MUST NOT silently ignore a high-risk constraint.

## Interoperability levels

Use the levels in [Conformance](CONFORMANCE.md). Textual file compatibility alone is not proof of behavioral compatibility.
