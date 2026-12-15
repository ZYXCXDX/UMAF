# ADR 0001: Enforce Authorization Outside the Agent Model

- **Status:** Accepted
- **Date:** 2026-12-16
- **Decision owner:** UMAF repository maintainer
- **Related contracts:** core/FOUNDATIONS.md, governance/ACCESS_CONTROL.md, tools/TOOLS_POLICY.md

## Context

Multi-agent systems use natural-language instructions to describe identity and behavior. Model output is probabilistic, tool descriptions may be misleading, and retrieved content may contain prompt injection. Treating an agent prompt or role name as the sole permission boundary allows an agent to request actions it should not be authorized to perform.

## Decision

All authorization decisions are enforced by a trusted runtime, tool gateway, operating system, or integration service outside model-generated text. Every operation is checked against authenticated subject, action, resource, task/workflow context, data classification, environment, and approval state. Authorization defaults to deny. Agent roles and skills describe responsibilities but do not grant permissions.

## Alternatives considered

1. **Prompt-only authorization:** rejected because model behavior and prompt context are not reliable enforcement boundaries.
2. **Role-based access without resource scope:** rejected because a broad role can grant more access than a specific task requires.
3. **Task-scoped authorization enforced by the runtime:** accepted because it supports least privilege, revocation, audit, and independent testing.

## Consequences

### Positive

- Permission decisions can be deterministic, testable, and auditable.
- Delegated agents can receive reduced task-scoped access.
- Prompt injection cannot directly grant authority.
- Tool access can be revoked independently of an agent's model instructions.

### Trade-offs

- Runtime integration must implement an authorization gateway or equivalent mechanism.
- Permission profiles and resource mappings require maintenance.
- Some workflows may pause for human approval rather than complete autonomously.

## Security and privacy impact

Authorization checks must occur before tool execution. Denials must be logged with safe metadata. Credentials are injected at runtime and never exposed to prompts, model context, or audit logs.

## Validation and revisit triggers

Verify with tests proving that unauthorized read/write/execute/publish actions are denied, that delegated permissions do not exceed the parent, and that revocation takes effect. Revisit if a consuming runtime introduces a new trusted policy enforcement boundary.
