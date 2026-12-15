# Agent Specification

## Purpose

An agent is a configured execution identity with a bounded mission. This contract defines the information that a runtime needs to register, select, invoke, govern, and evaluate an agent.

## Required profile fields

Every production agent MUST have:
- Stable `agent_id` and human-readable `display_name`.
- Version and lifecycle status.
- Purpose and explicit scope, including out-of-scope work.
- One or more roles and declared capabilities.
- Accepted inputs, expected outputs, and acceptance criteria.
- Owner accountable for behavior and maintenance.
- Runtime/provider constraints where required.
- Permission profile and tool allowlist.
- Data classes and memory namespaces it may access.
- Timeout, retry, cancellation, blocked, and escalation behavior.
- Evaluation criteria and evidence requirements.

The canonical data shape is defined by [agent.schema.json](../schemas/agent.schema.json). Runtime-specific fields belong in a documented extension, not in the portable core.

## Identity, role, capability, and permission

An identity is stable across display-name changes. A role describes responsibility; a capability describes work the agent is qualified to attempt; a permission authorizes an action against a resource. These are independent fields. A role or skill MUST NOT be treated as authorization.

## Scope design

Prefer narrow agents that own one coherent responsibility. Define exclusions so agents know when to escalate rather than improvise. General-purpose agents may be used for low-risk tasks when delegation overhead is not justified.

## Invocation contract

A runtime supplies a versioned task, minimum necessary context, permission-scoped tools, deadline, and output contract. The agent returns a structured result with status, artifacts, evidence, assumptions, risks, and unresolved questions. Model confidence alone is not acceptance evidence.

## Independent review

For material code, security, policy, or external-impact changes, implementation and approval SHOULD be separated. Reviewers should inspect the original acceptance criteria, artifact, and test evidence rather than relying solely on the implementer's summary.

## Security requirements

The runtime MUST enforce identity, permissions, quotas, isolation, tool allowlists, and approval gates outside the prompt. Treat all agent output as untrusted until validated. Do not persist secrets in prompts, memory, logs, or handoffs.
