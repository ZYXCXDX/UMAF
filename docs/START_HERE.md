# Start Here

UMAF is a modular reference framework. Use this path to find the right contract before adapting it to a runtime.

## 1. Understand the framework

Read [README](../README.md), [Architecture](architecture/overview.md), [Core Foundations](../core/FOUNDATIONS.md), [Terminology](../core/TERMINOLOGY.md), [Interoperability](../core/INTEROPERABILITY.md), and [Conformance](../core/CONFORMANCE.md).

## 2. Configure the system

1. Review [Agent Specification](../agents/AGENT_SPEC.md), [Lifecycle](../agents/LIFECYCLE.md), and [Registry](../agents/REGISTRY.md).
2. Inspect [canonical agent registry](../config/agent-registry.yaml).
3. Review [runtime controls](../config/runtime.yaml).
4. Configure [provider connections](../config/providers.yaml) through environment variables/secret management.
5. Review the [workflow definition](../config/workflow.yaml).

## 3. Implement orchestration and capabilities

Read [Orchestration](../orchestration/ORCHESTRATION.md), [Task Contract](../orchestration/TASK_CONTRACT.md), [Routing](../orchestration/ROUTING.md), [Handoff](../orchestration/HANDOFF.md), and [Failure Recovery](../orchestration/FAILURE_RECOVERY.md). Review the usable [structured research skill](../skills/structured-research/SKILL.md).

## 4. Secure integrations and data

Review [Tool Contract](../tools/TOOL_CONTRACT.md), [Tool Policy](../tools/TOOLS_POLICY.md), [MCP Guidance](../tools/MCP_GUIDANCE.md), [Security Baseline](../governance/security/BASELINE.md), [Access Control](../governance/ACCESS_CONTROL.md), and [Data Governance](../governance/DATA_GOVERNANCE.md).

## 5. Validate and operate

Run `python scripts/validate_repo.py`. Then review [Testing](../testing/TEST_STRATEGY.md), [Evaluation](../evaluation/EVALUATION.md), [Red-Team Tests](../evaluation/RED_TEAM_TESTS.md), [Observability](../observability/OBSERVABILITY.md), and [Operations](OPERATIONS.md).

## Adoption sequence

Start with documentation and static validation. Add adapter-level translation next. Implement runtime integrations only when a target exists. Enable autonomous tools last, after permissions, observability, recovery, and approval paths are tested.
