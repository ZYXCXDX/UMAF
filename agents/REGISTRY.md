# Agent Registry Contract

## Purpose

The registry is the authoritative catalog of agent profiles used by an orchestrator or adapter. UMAF's canonical registry is `config/agent-registry.yaml`; `schemas/agent.schema.json` validates individual profiles.

## Required record

Each record contains schema version, stable agent ID, display name, semantic version, lifecycle status, purpose, roles, owner, capabilities, skills, and permission profile. Runtime adapter and provider constraints may be added when the consumer supports them.

## Identifier rules

- IDs are lowercase slugs and remain stable across display-name changes.
- IDs are never reused after retirement.
- Names are for display and are not routing keys.
- Registry versions and agent-profile versions are distinct.
- Retired profiles remain available for historical traceability but are never eligible for new tasks.

## Registry integrity

The registry MUST reject duplicate IDs, unknown permission profiles, invalid skill references, and agents whose lifecycle status is not eligible. The consuming runtime must verify that referenced tools, skills, providers, and memory namespaces exist and are approved.

## Selection contract

The orchestrator filters by status, task capability, data class, permission, runtime compatibility, provider requirements, availability, and evaluation eligibility. Only then may it rank candidates by soft preferences such as cost, latency, or quality.

## Change procedure

A registry change must update the configuration, schema if needed, agent profile documentation, routing references, and validation tests in one change. Permission expansions require security review and owner approval.
