# UMAF JSON Schema Contracts

## Purpose

Schemas define the portable structure and constraints of UMAF records. They do not execute workflows, authorize tools, protect secrets, or prove runtime compatibility.

All schemas use JSON Schema Draft 2020-12 and stable identifiers under `https://umaf.dev/schemas/`.

## Canonical configuration schemas

| Schema | Canonical document | Responsibility |
|---|---|---|
| `registry.schema.json` | `config/agent-registry.yaml` | Registry metadata, permission profiles, and profile collection |
| `agent.schema.json` | Each `agents[]` record | Identity, purpose, status, roles, capabilities, skills, and permission reference |
| `providers.schema.json` | `config/providers.yaml` | Provider protocol, environment references, capabilities, limits, and data handling |
| `runtime.schema.json` | `config/runtime.yaml` | Execution limits, retries, security, approvals, scheduling, observability, and memory |
| `workflow.schema.json` | `config/workflow.yaml` | Workflow metadata, steps, dependencies, completion, and failure behavior |

## Interchange and governance schemas

- `task.schema.json` — versioned task lifecycle and acceptance record.
- `handoff.schema.json` — transfer of ownership and minimum necessary task context.
- `tool.schema.json` — callable tool metadata, risk class, schemas, permissions, and audit requirement.
- `memory-record.schema.json` — governed memory metadata, provenance, classification, and lifecycle.
- `audit-event.schema.json` — attributable security and side-effect event.

## Validation requirements

- Validate JSON/YAML syntax and reject duplicate YAML keys.
- Validate every schema document against Draft 2020-12.
- Validate every canonical configuration against its schema.
- Validate every agent profile against agent.schema.json.
- Run semantic checks across files: unique IDs, permission-profile references, skill references, workflow agent references, and acyclic dependency graph.
- Validate Agent Skill frontmatter and package-directory name.
- Resolve local Markdown links and reject empty/unfinished documentation.

The implementation is `scripts/validate_repo.py`; GitHub Actions runs it on pushes and pull requests.

## Security boundary

A valid schema is not an authorization decision. The runtime must enforce permissions, data classification, approval gates, retention, and side-effect controls independently.
