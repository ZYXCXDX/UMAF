# Universal Multi-Agent Framework (UMAF)

> A comprehensive, provider-neutral framework for designing, documenting, configuring, evaluating, and operating interoperable multi-agent systems.

**Repository:** `ZYXCXDX/UMAF` · **Visibility:** Private · **Default branch:** `main`  
**Maturity:** Initial foundation · **Scope:** Comprehensive (modular, not enterprise-certified)

## Purpose

UMAF organizes the knowledge, contracts, configuration conventions, governance practices, and reusable templates needed to build multi-agent systems across model providers and agent runtimes. It distinguishes portable documentation from runtime-specific configuration and executable code.

## Core principles

- **Provider-neutral by design:** keep shared concepts independent of a specific model vendor.
- **Runtime-aware, not runtime-magical:** a file has no operational effect unless a runtime, loader, adapter, or application reads it.
- **Least privilege:** scope tools, credentials, data access, and delegation.
- **Human oversight:** require approval for consequential, destructive, or externally visible actions.
- **Traceability:** record task ownership, handoffs, decisions, evaluations, and changes.
- **Composable adoption:** modules can be adopted independently.
- **Validated configuration:** machine-readable files should have schemas and automated checks.
- **Secure defaults:** never commit secrets, private user data, or production credentials.

## Architecture map

| Area | Responsibility |
|---|---|
| `core/` | Shared concepts, terminology, principles, and contracts |
| `agents/` | Agent profiles, roles, lifecycle, and registries |
| `orchestration/` | Coordination, routing, delegation, handoffs, and recovery |
| `skills/` | Reusable capability packages and authoring conventions |
| `memory/` | Context, memory lifecycle, retrieval, and state |
| `providers/` | Provider/model abstraction and adapter guidance |
| `tools/` | Tool contracts, MCP integration, and permissions |
| `workflows/` | Workflow patterns and execution templates |
| `governance/` | Security, privacy, risk, policy, and change control |
| `observability/` | Events, logs, traces, metrics, and audit |
| `evaluation/` | Quality, safety, reliability, and performance evaluation |
| `testing/` | Test strategy, scenarios, fixtures, and acceptance |
| `schemas/` | Machine-readable configuration and interchange schemas |
| `adapters/` | Platform-specific instruction/configuration bridges |
| `templates/` | Starter templates for agents, skills, workflows, and policies |
| `examples/` | Illustrative system patterns and end-to-end scenarios |
| `docs/` | Architecture, onboarding, operations, and reference guides |

## Start here

1. Follow the [getting started guide](docs/GETTING_STARTED.md).
2. Read [the architecture overview](docs/architecture/overview.md).
3. Review [core foundations](core/FOUNDATIONS.md).
4. Understand the [agent lifecycle](agents/LIFECYCLE.md).
5. Review [orchestration](orchestration/ORCHESTRATION.md) and [handoffs](orchestration/HANDOFF.md).
6. Define tool permissions using the [security baseline](governance/security/BASELINE.md).
7. Validate runtime-specific configuration before deployment.

## Compatibility and conventions

`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, and `SKILL.md` are recognized only by runtimes that implement their respective conventions and discovery rules. Other Markdown files are documentation unless explicitly loaded. YAML, JSON, and TOML files are configuration artifacts only when a consuming application validates and uses them.

UMAF aims for portability, but it does not claim that every agent runtime can consume every file directly. Use adapters and explicit compatibility notes.

## Security

Read [SECURITY.md](SECURITY.md) and the [security baseline](governance/security/BASELINE.md). Never commit API keys, access tokens, passwords, private keys, personal data, or credential-bearing URLs. Use placeholders and environment-variable references in examples.

## Project status and non-goals

UMAF currently provides documentation and starter conventions. It is not itself an agent runtime, hosted orchestration service, model gateway, or certification program. Provider integrations, executable orchestration, and enforcement controls must be implemented and tested in the consuming system.

## License

No open-source license has been selected. Unless and until a license is added, all rights are reserved by the repository owner.
