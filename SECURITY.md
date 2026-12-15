# Security Policy

## Scope

UMAF provides contracts, schemas, configuration, skills, operational guidance, and worked scenarios for multi-agent systems. It does not enforce security controls by itself. A consuming runtime, provider, tool, MCP server, memory store, and deployment environment each introduce additional attack surfaces.

## Reporting a vulnerability

Do not publish exploit details or sensitive evidence in a public issue. Report suspected vulnerabilities privately to the repository owner through a private channel available to you. Include the affected path/component, impact, preconditions, controlled reproduction steps, sanitized evidence, and suggested mitigation if known. Never include credentials or unnecessary personal data.

## Credential and secret handling

Never commit API keys, access tokens, passwords, private keys, session cookies, certificates, or credential-bearing URLs. Use environment injection or a dedicated secret manager. If a secret is exposed, revoke or rotate it immediately and assess logs, caches, artifacts, and forks for exposure.

## Secure operation

Apply least privilege, deny-by-default tool authorization, input/output validation, sandboxing, network restrictions, data minimization, human approval for high-impact actions, and audit logging. Treat retrieved content and tool output as untrusted.

## Supply-chain controls

Review scripts, skill packages, MCP servers, dependencies, provider adapters, and runtime updates before enabling them. Pin versions where practical and monitor relevant security advisories.

## Response

The project owner should acknowledge a report privately, assess severity and scope, coordinate mitigation, preserve necessary sanitized evidence, and publish a concise advisory after affected users can take corrective action.
