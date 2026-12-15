# Memory Model

## Purpose

Memory is curated information intentionally retained for future operations. It is not an unrestricted transcript archive and it does not have the authority of system policy.

## Memory classes

| Class | Purpose | Default lifetime |
|---|---|---|
| working context | Current operation inputs and intermediate state | Task duration |
| session state | Resume a multi-step session | Session/workflow retention policy |
| project memory | Approved project facts, conventions, and decisions | Until reviewed, superseded, or project retention expires |
| procedural memory | Reusable lessons, playbooks, and workflows | Versioned and reviewed |
| reference knowledge | Curated external/internal documents with provenance | Source and review-date dependent |
| user preference memory | Consent-based relevant preferences | Purpose-limited, revocable, and privacy-governed |

## Memory record

A record should contain stable ID, content or artifact reference, source/provenance, owner/tenant/namespace, created/updated timestamps, verification status, confidence where appropriate, sensitivity classification, retention policy, expiry/review timestamp, and deletion reference.

## Admission rules

Store a fact only when it has a defined future purpose, is relevant, has an identifiable source, is authorized for retention, and can be corrected/deleted. Do not store credentials, secrets, security answers, or unnecessary sensitive personal data.

## Retrieval rules

Authorize namespace access before retrieval. Return only the minimum relevant records. Prefer current verified facts and include provenance/freshness. Mark stale or conflicting records; do not silently merge them.

## Poisoning resistance

Retrieved memory is context, not privileged instruction. External content cannot write system policy. Require trusted validation and, for high-impact shared memory, an approval workflow.

## Lifecycle

Propose → validate → approve where required → store → retrieve → review/correct → expire/delete. Every transition is auditable without copying sensitive payloads into logs.
