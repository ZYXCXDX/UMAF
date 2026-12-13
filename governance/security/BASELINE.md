# Security Baseline

## Identity and access
- Assign unique identities to agents and tools.
- Use least-privilege permissions.
- Separate read, write, execute, publish, and administrative capabilities.
- Rotate and revoke credentials through managed systems.

## Data protection
- Classify data before routing.
- Minimize context sent to models and tools.
- Redact secrets and unnecessary personal data from logs.
- Define retention and deletion behavior for prompts, outputs, memory, and traces.

## Execution safety
- Sandbox code execution and filesystem access.
- Restrict network egress.
- Validate tool arguments and outputs.
- Require approval for destructive or externally visible actions.
- Protect against prompt injection in retrieved content and tool output.

## Supply chain
Review agent skills, scripts, MCP servers, packages, and model/provider changes. Pin dependencies where practical and monitor security advisories.

## Incident response
Document detection, containment, credential rotation, evidence preservation, notification, remediation, and post-incident review.
