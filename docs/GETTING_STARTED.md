# Getting Started

This guide takes a new UMAF deployment from repository checkout to a controlled, testable multi-agent design.

## 1. Establish the deployment boundary

Record the runtime, provider(s), deployment environment, users/tenants, data locations, tools, MCP servers, memory stores, external dependencies, and accountable operators. Decide whether the first deployment is local development, internal testing, or production.

Do not connect production data or external side-effecting tools until the security and approval model is agreed.

## 2. Define the agents

Start from `config/agent-registry.yaml`. Give each agent a stable identifier, bounded purpose, role, capabilities, input/output contract, owner, permission profile, and evaluation criteria. Keep orchestrator, implementer, and reviewer responsibilities separate for consequential work.

## 3. Configure runtime controls

Review `config/runtime.yaml`. Set appropriate task timeout, retry ceiling, concurrency, delegation depth, tool-call limits, audit behavior, and human approval requirements. Start with deny-by-default external actions.

## 4. Configure providers

Review `config/providers.yaml`. Set endpoint/model environment variables and populate credentials in the runtime environment or secret manager. Leave a provider disabled until credentials, region, terms, and data-classification approval are verified.

## 5. Define workflows

Start with `config/workflow.yaml`. Every step must have an owner, bounded timeout, explicit dependencies, output, validation, and a failure/approval path. Side-effecting steps must be isolated behind approval and idempotency controls.

## 6. Connect tools and skills

Use `tools/TOOL_CONTRACT.md` for tool definitions and `tools/MCP_GUIDANCE.md` for MCP server onboarding. Review `skills/structured-research/SKILL.md` as the canonical Agent Skills implementation in this repository.

## 7. Validate and test

```bash
python -m pip install -r requirements-dev.txt
python scripts/validate_repo.py
```

Then implement target-runtime contract tests, workflow integration tests, denied-permission tests, resilience tests, and adversarial tests. Static repository validation is not a substitute for runtime testing.

## 8. Operate safely

Assign a human owner, define operational SLOs, configure alerts, audit external side effects, test recovery and shutdown, and review provider/model/tool changes before deployment. Follow [Operations](OPERATIONS.md) and [Enterprise Readiness](../governance/ENTERPRISE_READINESS.md).
