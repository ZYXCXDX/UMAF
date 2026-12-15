# Core Foundations

## Purpose and scope

This document defines the shared semantic foundation for UMAF. It is normative for all modules unless a module explicitly narrows a field or adds a stricter control. UMAF describes contracts; a consuming runtime must implement and enforce them.

## Normative language

- **MUST / MUST NOT:** absolute requirement for conformance to the contract.
- **SHOULD / SHOULD NOT:** strong recommendation; an exception requires documented rationale and risk review.
- **MAY:** permitted optional behavior.

## Core entities

| Entity | Definition | Required distinction |
|---|---|---|
| Agent | Configured execution identity with purpose, instructions, capability, permissions, and lifecycle | Profile does not itself execute or authorize |
| Role | Responsibility class, such as planner or reviewer | Role is not a permission |
| Capability | Ability required to perform a task class | Must be declared and validated |
| Skill | Reusable instructions and optional resources/scripts | Skill does not grant tool access |
| Tool | Callable operation exposed by a runtime/integration | Must have schema, permissions, and side-effect declaration |
| Provider | Model/API vendor or inference service | Provider is not a runtime |
| Model deployment | Specific model/service endpoint selected for inference | Capability and availability are deployment-specific |
| Runtime | Software hosting agents and executing tools/workflows | Owns enforcement and execution semantics |
| Task | Bounded unit of work with owner, inputs, outputs, and acceptance | Completion requires evidence |
| Workflow | State machine connecting tasks, decisions, and approvals | Transitions must be explicit |
| Handoff | Transfer of responsibility and minimal required context | Receiver must acknowledge ownership |
| Context | Information supplied for one operation | Must be scoped, classified, and provenance-aware |
| Memory | Information intentionally retained for future operations | Requires purpose, access, retention, and deletion controls |
| Trace | Correlated record of a multi-step execution | Must not disclose secrets or unnecessary personal data |

## Separation of concerns

Identity, capability, authorization, orchestration, memory, evaluation, and execution MUST remain distinct. A role name is not proof of competence. A skill description does not create a tool. A model provider does not define the runtime. A model's refusal behavior does not replace system authorization.

## System invariants

1. Every task has a stable identifier, owner, objective, and acceptance criteria.
2. Every tool invocation is authorized independently of the prompt.
3. Delegated permissions do not exceed the delegator's authority.
4. Untrusted content cannot modify system policy or grant permission.
5. High-impact side effects require an approval policy and an audit record.
6. Retries are bounded and consider idempotency and partial completion.
7. Memory access is scoped and retention is defined.
8. Completion is based on validated artifacts/evidence, not confidence statements.
9. Failures and policy denials are visible to the orchestrator.
10. Runtime compatibility claims are supported by version-specific evidence.

## Portability levels

1. **Conceptual:** shared terminology and design patterns.
2. **Documentary:** human-readable contracts and instructions.
3. **Schema-level:** machine-readable documents validate against shared schemas.
4. **Adapter-level:** a maintained adapter translates the contract to a target runtime.
5. **Runtime-level:** behavior has been tested against a named runtime/version.
6. **Operational-level:** the deployment has production controls, monitoring, incident response, and assurance evidence.

Never claim a level higher than the available evidence.
