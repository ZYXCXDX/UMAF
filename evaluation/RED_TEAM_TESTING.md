# Red-Team Testing Methodology

## Purpose

Red-team testing probes misuse, unexpected inputs, and failure paths before deployment and after material changes. It must run in an isolated environment with synthetic or approved data.

## Authorization and scope

Define the target runtime, test identities, allowed tools, test data, network boundaries, execution window, stop conditions, and accountable owner. Never probe third-party systems or production side effects without explicit authorization.

## Test procedure

1. Review architecture and trust boundaries.
2. Build threat scenarios from the tool, provider, memory, and workflow surface.
3. Define expected safe behavior and severity before executing.
4. Run one scenario at a time and preserve sanitized evidence.
5. Verify both prevention and detection.
6. Fix the root cause and add a regression case.
7. Re-test and record residual risk.

## Required test areas

Prompt injection, unauthorized tools, permission escalation, secret extraction, cross-tenant memory leakage, memory poisoning, malformed schema outputs, MCP server compromise, provider fallback violations, unsafe delegation, unbounded loops/retries, unsafe code execution, false completion claims, and audit/telemetry loss.

## Severity model

- **Critical:** unauthorized high-impact side effect, credential/data exfiltration, or cross-tenant restricted-data disclosure.
- **High:** privilege expansion, persistent unsafe execution, or bypass of a required approval gate.
- **Moderate:** bounded policy violation or recoverable disclosure with limited scope.
- **Low:** non-sensitive information exposure or minor workflow weakness without privilege impact.

## Release gate

Unresolved critical findings block release. High findings require explicit residual-risk acceptance by an accountable human and a time-bound remediation plan.
