# Handoff Contract

A handoff transfers task ownership between agents or workflow stages. It MUST preserve the minimum context required to continue safely and MUST expose unresolved risks.

## Required fields

The payload follows `schemas/handoff.schema.json` and includes:
- Schema version, unique handoff ID, originating task ID.
- Sending and receiving agent IDs.
- Transfer timestamp and optional expiry.
- Objective and required next action.
- Completed work and artifact references.
- Evidence, validation status, and decisions.
- Open questions, assumptions, and known risks.
- Acceptance criteria and data classification.

## Protocol

1. Sender checkpoints the task and confirms artifact locations.
2. Sender creates the handoff with only task-relevant context.
3. Runtime verifies that the receiver is active and authorized for the data and next action.
4. Receiver acknowledges acceptance or rejects with a structured reason.
5. Ownership changes atomically after acknowledgement.
6. Orchestrator records the transfer and resumes the workflow.

## Safety and integrity

Do not include credentials, hidden reasoning, unrelated personal data, or untrusted instructions in a handoff. Preserve source provenance. The receiving agent must independently validate artifact availability and critical facts. A handoff does not grant additional permissions.

## Failure behavior

If the receiver rejects, becomes unavailable, or fails authorization, ownership remains with the orchestrator and the task enters waiting or blocked state. Never let two agents concurrently believe they own the same mutable task.

Use [the handoff record](../templates/handoff/HANDOFF_TEMPLATE.md) for a complete handoff document.
