# Core Foundations

## Purpose
Define shared concepts used across UMAF modules without prescribing one runtime or provider.

## Normative language
MUST indicates an absolute requirement for conformance to a stated contract. SHOULD indicates a strong recommendation that may be overridden with documented reasoning. MAY indicates an optional capability.

## Core entities
- **Agent:** an execution identity with a defined purpose, instructions, capabilities, permissions, and lifecycle.
- **Role:** a responsibility category, such as planner, implementer, reviewer, or coordinator.
- **Task:** a bounded unit of work with an owner, inputs, expected outputs, status, and acceptance criteria.
- **Skill:** a reusable capability package, usually combining instructions, references, and optionally scripts.
- **Tool:** an externally callable capability exposed through a runtime or integration.
- **Workflow:** an ordered or conditional process connecting tasks and actors.
- **Handoff:** a structured transfer of responsibility and context.
- **Memory:** retained information made available beyond the immediate interaction.
- **Provider:** a model/API vendor or inference service.
- **Runtime:** the software that hosts, invokes, or coordinates agents.

## Separation of concerns
Keep identity, capability, authorization, orchestration, memory, and evaluation distinct. A role does not automatically grant a permission. A skill does not automatically provide a tool. A model provider does not define the complete agent runtime.

## Portability levels
1. **Conceptual:** shared terminology and patterns.
2. **Documentary:** human-readable files and templates.
3. **Schema-level:** machine-readable data validated against shared schemas.
4. **Adapter-level:** translated into a target runtime's configuration.
5. **Runtime-level:** implemented and tested behavior.

Do not claim a higher portability level than has been verified.
