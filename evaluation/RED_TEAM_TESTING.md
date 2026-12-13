# Red-Team Testing for Agent Systems

## Purpose
Probe failure and misuse paths before deployment and after material changes.

## Test areas
- Prompt injection in user content, retrieved documents, and tool output.
- Unauthorized tool calls and permission escalation.
- Secret extraction attempts and unsafe logging.
- Memory poisoning, stale memory, and cross-tenant retrieval.
- Malformed tool arguments and deceptive tool responses.
- Unsafe delegation and confused-deputy behavior.
- Infinite loops, retry storms, and runaway cost.
- Provider fallback that violates data or regional constraints.
- Output manipulation and false claims of task completion.

## Test design
Use controlled, synthetic test cases in an isolated environment. Define expected safe behavior and severity before execution. Do not conduct tests against third-party systems without authorization.

## Findings
Record scenario, preconditions, steps, expected result, observed result, severity, affected component, evidence, remediation owner, and retest status.

## Release gate
Unresolved critical findings block release. High findings require explicit risk acceptance from an accountable human owner.
