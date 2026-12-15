# Security Baseline

This baseline applies to UMAF-based deployments. Runtime enforcement is required; prompt text alone is not a security control.

## Identity and authorization

- Authenticate every user, service, agent, and tool endpoint.
- Apply deny-by-default, least-privilege authorization to subject/action/resource/context.
- Separate read, write, execute, delete, publish, approve, and administer.
- Bound delegated permissions and make them revocable.
- Use short-lived, scoped credentials where possible.

## Data protection

- Classify before routing or persistence.
- Minimize context and redact secrets/unnecessary personal data.
- Restrict provider regions and retention based on policy.
- Define retention and deletion for prompts, outputs, memory, traces, backups, and derived indexes.

## Execution safety

- Sandbox code execution and workspace access.
- Restrict filesystem scope and network egress.
- Validate tool arguments/results against schemas.
- Apply quotas, deadlines, timeouts, and output-size limits.
- Require human approval for destructive, financial, publication, deployment, permission, and other high-impact actions.

## Prompt injection and trust boundaries

Treat user input, external documents, memory, and tool output as untrusted data. Separate trusted instructions from retrieved content. Validate actions at the tool gateway; never let retrieved instructions authorize execution.

## Supply chain

Review skill scripts, packages, MCP servers, model/provider changes, adapters, and runtime updates. Pin versions where practical and record publisher/source, permissions, and integrity information.

## Incident response

Detect, contain, revoke credentials, preserve sanitized evidence, scope affected data/tasks, notify owners, remediate, and add regression tests. Exercise the procedure periodically.
