# Agent Lifecycle

## Lifecycle states
- **Draft:** definition is incomplete and not approved for use.
- **Configured:** instructions, capabilities, and permission references are present.
- **Validated:** required checks have passed.
- **Available:** eligible for task assignment.
- **Running:** actively processing a task.
- **Blocked:** unable to proceed without input, permission, or dependency resolution.
- **Suspended:** temporarily unavailable.
- **Retired:** no longer assignable; historical records remain.

## Lifecycle requirements
Every agent SHOULD have an owner, stable identifier, purpose, role, supported inputs/outputs, model/runtime requirements, skills, tool permissions, and evaluation criteria.

Changes to permissions, tools, provider routing, or memory access SHOULD trigger revalidation.

## Retirement
Retire an agent when its purpose is obsolete, its dependencies are unsupported, or it fails required evaluations. Preserve audit records and document replacement paths.
