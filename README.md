# Universal Multi-Agent Framework (UMAF)

UMAF is a provider-neutral reference framework for designing, configuring, governing, evaluating, and operating multi-agent systems. It combines normative contracts, operational procedures, schemas, canonical configuration, reusable skills, worked scenarios, and platform adapters.

**Repository:** ZYXCXDX/UMAF · **Default branch:** main · **Scope:** Comprehensive and enterprise-oriented · **Maturity:** Maintained framework foundation.

> Enterprise-oriented describes the depth of governance and operations guidance. UMAF is not a certification, audit opinion, security guarantee, or regulatory compliance attestation.

## What UMAF provides

- Shared domain model for agents, roles, capabilities, tasks, workflows, tools, skills, providers, memory, and handoffs.
- Lifecycle and orchestration contracts with routing, concurrency, cancellation, recovery, and human approval.
- Provider and tool integration boundaries, including MCP trust controls.
- Governed memory and context model.
- Security, access control, data governance, risk, change control, observability, evaluation, and operations procedures.
- JSON Schemas and canonical YAML configuration under `schemas/` and `config/`.
- A usable Agent Skill package under `skills/structured-research/`.
- Repository validation and GitHub Actions checks.
- Runtime mapping notes for Codex, Claude Code, Gemini CLI, and general coding agents.

## Core design rules

1. **Separate responsibility from authority.** Roles, prompts, and skills describe work; only the runtime can enforce permissions.
2. **Treat content as untrusted by default.** User input, retrieved material, memory, model output, and tool output do not grant authority.
3. **Constrain delegation.** A child agent receives only task-scoped context and permissions.
4. **Make completion evidence-based.** Every task has observable acceptance criteria and evidence.
5. **Keep side effects controlled.** Destructive or external actions need idempotency, audit, and human approval.
6. **Preserve portability honestly.** A common YAML shape does not make runtimes behaviorally equivalent.
7. **Keep secrets outside Git.** Configurations reference environment variables or a secret manager; never store credential values here.

## Repository map

| Directory | Operational purpose |
|---|---|
| `core/` | Canonical concepts, terminology, interoperability, and conformance |
| `agents/` | Agent specification, roles, lifecycle, registry, and profiles |
| `orchestration/` | Task lifecycle, routing, handoffs, scheduling, and recovery |
| `skills/` | Skill authoring and usable Agent Skill packages |
| `memory/` | Context selection, memory governance, retention, and privacy |
| `providers/` | Provider adapter contract, capability records, routing, and failover |
| `tools/` | Tool contracts, MCP integration, and authorization expectations |
| `workflows/` | Workflow contract and design requirements |
| `config/` | Canonical agent, provider, runtime, and workflow configuration |
| `schemas/` | JSON Schema contracts used by the validator |
| `governance/` | Security, access, risk, data, change, incident, and enterprise readiness |
| `observability/` | Events, logs, traces, metrics, audit, and SLOs |
| `evaluation/` | Quality evaluation and controlled adversarial test cases |
| `testing/` | Test strategy and acceptance gates |
| `adapters/` | Platform-specific mappings and compatibility records |
| `templates/` | Completed starter records for common framework artifacts |
| `examples/` | Worked end-to-end reference scenarios |
| `scripts/` | Repository validation and maintenance utilities |
| `.github/` | Pull request conventions and automated validation |

## Start in the right order

1. Read [Getting Started](docs/GETTING_STARTED.md) and [Architecture](docs/architecture/overview.md).
2. Adopt the [core foundations](core/FOUNDATIONS.md), [terminology](core/TERMINOLOGY.md), and [conformance model](core/CONFORMANCE.md).
3. Configure agents using [Agent Specification](agents/AGENT_SPEC.md), [Agent Registry](agents/REGISTRY.md), and [config/agent-registry.yaml](config/agent-registry.yaml).
4. Configure runtime limits and workflow state using [config/runtime.yaml](config/runtime.yaml) and [config/workflow.yaml](config/workflow.yaml).
5. Configure provider connections in [config/providers.yaml](config/providers.yaml). Add credentials only to the environment or a secret manager.
6. Apply [tool governance](tools/TOOLS_POLICY.md), [security baseline](governance/security/BASELINE.md), and [data governance](governance/DATA_GOVERNANCE.md) before enabling tools.
7. Review the [structured research skill](skills/structured-research/SKILL.md).
8. Run repository validation and the target runtime's contract and integration tests.

## Validate this repository

Requires Python 3.10 or newer.

```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
python -m pip install -r requirements-dev.txt
python scripts/validate_repo.py
```

GitHub Actions runs the same repository validation on pushes and pull requests to `main`. A passing repository validation checks documentation and configuration consistency; it does not execute a provider, launch agents, or prove deployment security.

## Runtime and platform compatibility

UMAF's contracts are platform-neutral. Instruction discovery is not. Codex uses the AGENTS.md convention; Gemini CLI uses configurable context files, defaulting to GEMINI.md; Claude Code uses CLAUDE.md and supports AGENTS.md in supported configurations. Agent Skills use a folder containing SKILL.md, but individual runtimes can differ in supported optional features.

See [adapter compatibility](adapters/COMPATIBILITY.md), [the compatibility matrix](adapters/COMPATIBILITY_MATRIX.md), and the official links in each adapter guide. Compatibility entries must identify the exact target version and evidence. Documentation mappings are not runtime tests.

## Enterprise adoption

UMAF supplies a control framework and an evidence model. A deploying organization still needs accountable owners, implementation evidence, threat modeling, legal/privacy review, incident response, retention enforcement, provider approvals, operational SLOs, and independent assurance appropriate to its risk.

See [Enterprise Readiness](governance/ENTERPRISE_READINESS.md) and the [incident response runbook](governance/INCIDENT_RESPONSE.md). Do not claim compliance with a standard merely because a project uses UMAF.

## License

No open-source license has been granted in this repository. All rights remain with the repository owner until a license is explicitly added.
