# Security Policy

## Reporting
Do not disclose vulnerabilities in public issues. Contact the repository owner through a private channel available to them and provide a concise description, impact, reproduction steps, and suggested mitigation.

## Scope
This repository contains framework documentation and examples. A consuming implementation may introduce additional risks through model access, tools, plugins, memory stores, credentials, networks, and delegated execution.

## Secret handling
- Never commit API keys, access tokens, passwords, private keys, session cookies, or credential-bearing URLs.
- Use environment variables or a dedicated secret manager.
- Use placeholders such as `YOUR_API_KEY` in examples.
- Rotate credentials immediately if exposure is suspected.
- Do not store secrets in agent memory, prompts, logs, traces, or task artifacts.

## Responsible operation
Apply least privilege, explicit approvals, input/output validation, sandboxing, audit logging, and data minimization. Review third-party tools and MCP servers before enabling them.
