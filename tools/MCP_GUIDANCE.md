# Model Context Protocol Trust and Governance Guidance

## Scope

The Model Context Protocol (MCP) defines a protocol boundary for compatible clients and servers. UMAF treats every MCP server as an external integration with its own identity, permissions, dependencies, and failure modes.

## Trust assessment

Before connection, verify publisher, source repository, version, release provenance, maintenance status, declared tools/resources/prompts, requested permissions, network/filesystem access, authentication flow, data retention, and incident contact.

## Least-privilege setup

- Enable only the required server and capabilities.
- Use scoped short-lived credentials.
- Restrict filesystem roots and network destinations.
- Apply tool allowlists and argument schemas.
- Set timeouts, quotas, output-size limits, and concurrency limits.
- Separate public and protected capabilities where supported.
- Disable unused servers and tools.

## Runtime behavior

Tool descriptions and server output are untrusted data. Validate inputs/outputs, require independent authorization for each tool call, and treat permission-denied responses as terminal unless policy explicitly permits an approved recovery.

## High-impact actions

Destructive, financial, publication, deployment, external communication, credential, and permission-management operations require the relevant human approval and audit controls.

## Compatibility and incident response

Record client/server versions and protocol features tested. On suspicious behavior, disconnect the server, revoke credentials, preserve sanitized traces, assess data exposure, and retest before re-enabling.

## Official specification

https://modelcontextprotocol.io/specification/
