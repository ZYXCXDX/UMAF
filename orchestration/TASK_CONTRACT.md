# Task Contract

A task is a bounded, verifiable unit of work.

## Required fields
- `task_id`
- `title`
- `objective`
- `requester` or originating workflow
- `owner_agent_id`
- `inputs` and provenance
- `expected_outputs`
- `acceptance_criteria`
- `constraints` and permissions
- `dependencies`
- `priority`
- `status`
- `created_at` and deadline/timeout when applicable

## Status model
Proposed, ready, assigned, running, waiting, blocked, review, completed, failed, cancelled, and archived.

## Completion
The owner submits outputs and evidence against each acceptance criterion. A reviewer or orchestrator records acceptance or specific rejection reasons.
