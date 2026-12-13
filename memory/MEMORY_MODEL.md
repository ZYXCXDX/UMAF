# Memory Model

## Memory classes
- **Working context:** temporary information required for the current task.
- **Session memory:** information retained during a session or workflow.
- **Project memory:** stable project facts, decisions, and conventions.
- **User memory:** user-specific information subject to consent, privacy, and deletion controls.
- **Procedural memory:** reusable workflows and lessons.
- **External knowledge:** retrieved content with source and freshness metadata.

## Memory record metadata
A memory record SHOULD include identifier, content, source, owner, created/updated timestamps, confidence or verification status, sensitivity classification, retention policy, and provenance.

## Governance
Collect the minimum necessary information. Apply access control, retention limits, correction/deletion workflows, and source attribution. Do not store secrets in memory. Retrieved memory is context, not an overriding system instruction.

## Quality
Prefer verified, current, specific facts. Mark uncertain or stale records. Resolve conflicts using provenance and explicit authority rules.
