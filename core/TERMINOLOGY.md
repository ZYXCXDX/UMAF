# Canonical Terminology

Use these definitions consistently across UMAF. A platform may use different names; document the mapping in its adapter rather than changing the core term.

| Term | Definition |
|---|---|
| Agent | Configured execution identity with bounded purpose, instructions, capabilities, permissions, and lifecycle |
| Agent run | One execution instance of an agent against a task |
| Agent runtime | Software that hosts/invokes agents and enforces execution controls |
| Orchestrator | Component that decomposes work, routes tasks, tracks state, and validates completion |
| Role | Responsibility category assigned to an agent |
| Capability | Declared ability required to perform a defined class of work |
| Permission | Authorization to perform an action on a resource under stated conditions |
| Skill | Reusable package of task instructions and supporting resources |
| Tool | Callable operation exposed to an agent by a runtime or integration |
| Provider | Model API vendor or inference service |
| Model deployment | Specific model identifier, endpoint, region, and configuration |
| Task | Bounded unit of work with inputs, owner, expected outputs, status, and acceptance criteria |
| Workflow | Versioned state machine coordinating tasks, decisions, and approvals |
| Handoff | Structured transfer of responsibility and minimum necessary context |
| Context | Information supplied to an agent for one operation |
| Memory | Information intentionally retained and made retrievable across operations |
| Namespace | Logical partition used to scope memory or resources |
| Provenance | Record of where data came from and how it was transformed |
| Trace | Correlated sequence of spans/events for one execution |
| Audit event | Attributable record of a security-relevant decision or side effect |
| Evaluation | Repeatable assessment against defined task/safety/performance criteria |
| Adapter | Translation boundary between UMAF contracts and a native platform |
| Conformance profile | Declared subset and level of UMAF contracts implemented by a system |
| Idempotency key | Stable key used to prevent duplicate execution of a side effect |
| Compensation | Explicit action to reconcile or reverse a completed side effect where possible |

## Terms that must not be conflated

- **Role vs permission:** reviewer role does not grant repository write access.
- **Skill vs tool:** a skill may instruct a tool's use but does not create or authorize it.
- **Memory vs transcript:** memory is curated retained data, not an unrestricted chat archive.
- **Provider vs runtime:** an inference API does not provide complete orchestration or policy enforcement.
- **Documented vs tested:** a written mapping does not prove runtime behavior.
- **Retry vs resume:** retry repeats an operation; resume continues from a verified checkpoint.
- **Failure vs rejection:** failure is an execution fault; rejection is an explicit policy/approval/validation decision.
