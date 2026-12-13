# Change Control

## Changes in scope
Apply change control to agent instructions, skills, provider/model routing, tools, MCP servers, permissions, memory policies, schemas, workflows, and deployment configuration.

## Change record
Each material change SHOULD include:
- Change ID and owner.
- Description and rationale.
- Affected agents, tools, data, and environments.
- Risk and privacy assessment.
- Compatibility and migration impact.
- Validation and evaluation evidence.
- Approval status and rollback plan.

## Review requirements
Security-sensitive changes require security review. Permission expansion and new external side effects require explicit approval. Changes to a workflow's completion conditions require acceptance criteria review.

## Release process
Use versioned artifacts, staged rollout, monitoring, and rollback. Preserve previous known-good configuration. Do not make unreviewed live changes from an agent conversation.

## Emergency changes
Emergency changes may use an expedited path only with a documented reason, accountable approver, bounded scope, and post-change review.
