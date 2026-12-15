# Adapter Compatibility Contract

## Purpose

This document defines how UMAF records compatibility with a target runtime. Compatibility must be evidence-based and scoped to an exact version.

## Compatibility levels

| Level | Meaning | Minimum evidence |
|---|---|---|
| C0 — Concept mapped | UMAF concepts have a documented target mapping | Mapping table and known gaps |
| C1 — Instruction discovered | The target loads the intended instruction files | Discovery test and observed precedence |
| C2 — Configuration accepted | The target accepts the mapped configuration/schema | Parser or startup validation |
| C3 — Integration works | Provider, skills, tools, MCP, and state integrations behave as expected | Automated contract/integration tests |
| C4 — Governed operation | Permissions, approvals, isolation, audit, recovery, and retention are operational | Security and operational evidence |

A target MUST NOT be labelled C3 or C4 based solely on file discovery or documentation.

## Required record

For every supported target, record product name, exact version, operating system, configuration mode, supported UMAF contracts, unsupported contracts, security mapping, test command, expected result, observed result, evidence URL, verification date, and maintainer.

## Translation rules

- Preserve the intent of every MUST-level requirement.
- Document any unsupported or lossy field.
- Never silently remove an approval, permission, data-classification, or retention constraint.
- Do not assume identical semantics from similarly named files.
- Prefer native enforcement over prompt-only instructions.

## Revalidation triggers

Re-test after a runtime release that changes context discovery, permission models, skills, MCP, structured outputs, subagents, or configuration precedence. Re-test before claiming a new conformance level.
