# Start Here

UMAF is a modular reference framework. Use this guide to find the right contract before adapting anything to a runtime.

## 1. Understand the framework
1. [README](../README.md) — project purpose and scope.
2. [Architecture overview](architecture/overview.md) — system layers and trust boundaries.
3. [Core foundations](../core/FOUNDATIONS.md) — shared entities and normative language.
4. [Terminology](../core/TERMINOLOGY.md) — canonical vocabulary.
5. [Conformance](../core/CONFORMANCE.md) — portability and evidence levels.
6. [Interoperability](../core/INTEROPERABILITY.md) — how to map contracts across runtimes.

## 2. Define your agents
Read [agent specification](../agents/AGENT_SPEC.md), [roles](../agents/ROLES.md), [lifecycle](../agents/LIFECYCLE.md), and [registry guidance](../agents/REGISTRY.md). Start from the [agent template](../agents/templates/AGENT_TEMPLATE.md) and review the illustrative [registry example](../config/agent-registry.example.yaml).

## 3. Design task coordination
Read [orchestration](../orchestration/ORCHESTRATION.md), [task contract](../orchestration/TASK_CONTRACT.md), [routing](../orchestration/ROUTING.md), [handoffs](../orchestration/HANDOFF.md), [failure recovery](../orchestration/FAILURE_RECOVERY.md), and [scheduling/concurrency](../orchestration/SCHEDULING_AND_CONCURRENCY.md).

## 4. Add capabilities and integrations
- [Skill governance](../skills/SKILL_GOVERNANCE.md) and [skill template](../skills/templates/SKILL_TEMPLATE.md).
- [Provider abstraction](../providers/PROVIDER_ABSTRACTION.md), [model capabilities](../providers/MODEL_CAPABILITIES.md), and [failover policy](../providers/FAILOVER_POLICY.md).
- [Tool contract](../tools/TOOL_CONTRACT.md), [tool policy](../tools/TOOLS_POLICY.md), and [MCP guidance](../tools/MCP_GUIDANCE.md).
- [Adapter compatibility](../adapters/COMPATIBILITY.md) and [compatibility matrix](../adapters/COMPATIBILITY_MATRIX.md).

## 5. Govern data, memory, and operations
Read [security baseline](../governance/security/BASELINE.md), [access control](../governance/ACCESS_CONTROL.md), [risk management](../governance/RISK_MANAGEMENT.md), [data governance](../governance/DATA_GOVERNANCE.md), and [enterprise readiness](../governance/ENTERPRISE_READINESS.md). Then review [memory governance](../memory/MEMORY_GOVERNANCE.md), [context management](../memory/CONTEXT_MANAGEMENT.md), [observability](../observability/OBSERVABILITY.md), and [operations](OPERATIONS.md).

## 6. Validate before adoption
- Validate JSON/YAML syntax and selected schema contracts using the repository validation script.
- Review [test strategy](../testing/TEST_STRATEGY.md), [evaluation](../evaluation/EVALUATION.md), and [red-team testing](../evaluation/RED_TEAM_TESTING.md).
- Confirm runtime behavior against exact versions; documentary mappings are not runtime proof.

## 7. Learn from examples and templates
Explore [examples](../examples/README.md), the [basic pipeline](../examples/basic-pipeline/README.md), and reusable templates for [agents](../agents/templates/AGENT_TEMPLATE.md), [tasks](../templates/task/TASK_TEMPLATE.md), [handoffs](../templates/handoff/HANDOFF_TEMPLATE.md), and [architecture decisions](../templates/adr/ADR_TEMPLATE.md).

## Adoption sequence
Start with documentation and manually review the target mapping. Add schema validation next. Implement an adapter only when there is a real consuming runtime. Enable tools and autonomous execution last, after permissions, observability, recovery, and human approval paths are in place.
