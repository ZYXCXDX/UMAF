# Memory Governance

## Purpose

Governed memory retains only information that has a clear operational purpose and an authorized lifecycle. It must not become an unbounded store of conversation history.

## Memory namespaces

Use separate namespaces for tenant, user, project, workflow, and agent-specific material. Cross-namespace retrieval is denied by default. Shared memory requires a named owner and an admission policy.

## Admission criteria

A candidate memory must have a purpose, source/provenance, owner and namespace, classification, verification status, timestamp, retention period or review date, and correction/deletion route.

## Content quality

Prefer stable, specific, verified facts. Store decisions with rationale and supersession state. Mark estimates and assumptions. Avoid duplicating canonical documents; store a reference and useful summary instead.

## Access and writes

Authorize before searching or retrieving. Writes require an approved namespace and schema. Shared project memory should be read-only for workers unless the task explicitly grants a scoped write capability. Agent output cannot self-promote into trusted policy.

## Poisoning controls

Treat user-provided or externally retrieved content as untrusted. Verify important facts before persistence. Require review for policy, permission, security, legal, or financial information.

## Lifecycle governance

Define create, update, read, review, expire, export, correct, delete, and backup behavior. Audit metadata and status without logging the sensitive memory payload.
