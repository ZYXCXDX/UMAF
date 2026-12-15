# MCP Server Onboarding Runbook

Use this runbook for every new or upgraded MCP server.

## Stage 1 — Identify

Record server name, publisher, source URL, version, checksum/signature where available, owner, maintenance status, license, dependencies, supported transport, and incident contact. Reject unknown binaries or packages without a verifiable source.

## Stage 2 — Inspect capabilities

Enumerate tools, resources, prompts, argument schemas, output shapes, side effects, and requested scopes. Classify each operation using the tool risk classes in `TOOLS_POLICY.md`. Do not enable capabilities that are not required for the workflow.

## Stage 3 — Configure isolation

Use a dedicated service identity, scoped credentials, restricted filesystem roots, allowed network destinations, output size limits, quotas, request timeouts, and environment separation. Store credential values only in a secret manager or runtime environment.

## Stage 4 — Test

Test normal operation, malformed arguments, unexpected output, permission denial, timeout, rate limit, server restart, cancellation, and partial side effects. Verify that the client does not treat server-provided text as privileged instructions.

## Stage 5 — Approve and monitor

Obtain owner/security approval, record exact client/server versions and capabilities enabled, configure audit and alerting, and document a disablement procedure.

## Stage 6 — Upgrade or retire

Review diffs and requested permission changes before upgrade. For retirement, disable the server, revoke credentials, remove it from allowlists, and preserve required audit evidence.

## Configuration boundary

MCP client configuration is runtime-specific. This repository does not assume one universal JSON/YAML config format. Use the target client's official configuration reference and keep secrets outside committed files.
