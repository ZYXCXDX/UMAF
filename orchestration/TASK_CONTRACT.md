# Task Contract

A task is a bounded, verifiable unit of work. The machine-readable structure is defined by `schemas/task.schema.json`.

## Required fields

| Field | Meaning |
|---|---|
| `schema_version` | Contract version, currently `1.0.0` |
| `task_id` | Stable unique task identifier |
| `title` | Short human-readable description |
| `objective` | Required outcome |
| `owner_agent_id` | Assigned agent ID or null before assignment |
| `status` | State from the task state model |
| `acceptance_criteria` | Observable conditions required for completion |

## Recommended fields

Include requester, priority, inputs with provenance and data classification, expected outputs, dependencies, deadline, timeout, permission requirements, risk level, workflow ID, retry budget, and artifact references.

## Task state model

| State | Meaning |
|---|---|
| proposed | Created but not approved for execution |
| ready | Inputs and criteria are valid |
| assigned | Owner is selected |
| running | Execution is active |
| waiting | Waiting for dependency or approval |
| blocked | Cannot proceed due to unresolved blocker |
| review | Output awaits independent verification |
| completed | Acceptance criteria passed |
| failed | Execution ended without accepted output |
| cancelled | Explicitly stopped |
| archived | Closed and retained for recordkeeping |

Transitions must be controlled by the workflow engine. A model cannot mark its own task completed without validation.

## Completion evidence

The owner submits artifacts, test results, source provenance, and a criterion-by-criterion status. A reviewer/orchestrator accepts the output or returns specific findings. If an authorized human waives a criterion, record the approver, reason, scope, and residual risk.
