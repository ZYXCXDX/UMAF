# Worked Reference Scenarios

The scenarios in this directory demonstrate complete task lifecycles, not automatic runtime compatibility. They define actors, state transitions, artifacts, safeguards, and acceptance criteria so an implementation team can translate them into its chosen workflow engine.

## Available scenario

- [Research and independent review pipeline](basic-pipeline/README.md) — a bounded source-backed research task with reviewer verification, provenance, escalation, and final synthesis.

## How to use a scenario

1. Confirm that the scenario matches the task's risk and data class.
2. Map the roles to agents declared in `config/agent-registry.yaml`.
3. Translate each step into the native runtime/workflow engine.
4. Bind tools and provider access through explicit permission profiles.
5. Preserve the task, handoff, approval, and audit state.
6. Run success, rejection, timeout, and failure-path tests before deployment.

A scenario is not production-ready merely because it is documented. Runtime enforcement, provider settings, tool permissions, data handling, and operational ownership must be implemented in the target environment.
