# Handoff Contract

A handoff transfers responsibility from one actor to another. It MUST preserve the minimum context required to continue safely and MUST identify unresolved risks.

## Required handoff fields
- `handoff_id`: unique identifier
- `task_id`: originating task
- `from_agent` and `to_agent`
- `objective`
- `completed_work`
- `artifacts`: references, not embedded secrets
- `decisions`: relevant decisions and rationale
- `open_questions`
- `known_risks`
- `required_next_action`
- `acceptance_criteria`
- `created_at`
- `status`

## Rules
The receiving agent should acknowledge the handoff, validate artifact accessibility, and report missing context before proceeding. Never transfer credentials or unnecessary personal data in handoff payloads.
