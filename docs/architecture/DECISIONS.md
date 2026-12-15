# Architecture Decision Records

Architecture Decision Records (ADRs) preserve why a material design choice was made, what alternatives were considered, and what evidence would cause the choice to be revisited.

## When an ADR is required

Create or update an ADR when a change affects core entity or task/handoff/workflow contracts; provider, runtime, storage, or orchestration boundaries; permission, trust, privacy, memory, or retention semantics; schema compatibility; a platform adapter's supported behavior; or a material performance/reliability/cost trade-off.

## Decision lifecycle

Use the structure in `templates/adr/ADR_TEMPLATE.md`. Proposed decisions are not normative until accepted by the accountable owner. Accepted ADRs are historical records; use a superseding ADR rather than rewriting the original rationale.

## Required contents

An ADR must contain context, decision, alternatives, consequences, security/privacy impact, validation, owner, status, and revisit triggers. Link it from the affected contract and list migration impact.

## Foundational decisions

The current design assumes provider-neutral core contracts, external runtime enforcement of permissions, schema-backed configuration, evidence-based compatibility, minimum-necessary context, and human approval for high-impact side effects. Record any reversal or refinement as a dated ADR.
