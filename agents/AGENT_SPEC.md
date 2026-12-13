# Agent Specification

## Required identity fields
An agent definition SHOULD declare:
- Stable ID and human-readable name.
- Purpose and scope.
- Owner or accountable maintainer.
- Primary role and optional secondary roles.
- Accepted input types and expected output contract.
- Capability references and required skills.
- Provider/model/runtime constraints, if any.
- Tool and data permission references.
- Memory scopes and retention constraints.
- Failure, escalation, and cancellation behavior.
- Evaluation criteria and lifecycle status.

## Identity versus execution
An agent profile describes intended behavior. The runtime remains responsible for enforcing authorization, resource limits, tool access, and isolation. Prompt text MUST NOT be treated as a substitute for technical access control.

## Specialization
Prefer narrow, composable agents with bounded responsibilities. Use a generalist when delegation overhead would exceed expected benefit.

## Independent review
For consequential changes, separate implementation from approval. The reviewer SHOULD receive requirements, artifacts, and test evidence rather than relying solely on the implementer's self-assessment.

## Agent output
Outputs SHOULD identify status, artifacts, evidence, assumptions, unresolved questions, and recommended next action. Structured output contracts belong in schemas.
