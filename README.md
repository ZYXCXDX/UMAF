# Universal Multi-Agent Framework (UMAF)

> An enterprise-oriented, provider-neutral knowledge, configuration, governance, and interoperability framework for designing and operating multi-agent systems.

**Repository:** `ZYXCXDX/UMAF`  
**Visibility:** Private  
**Default branch:** `main`  
**Status:** Foundation / documentation architecture

## Mission

UMAF provides a reusable, modular foundation for multi-agent systems across model providers, agent runtimes, orchestration frameworks, and development environments. It separates portable human-readable knowledge from runtime-specific configuration and executable implementation.

## Design principles

1. **Provider neutrality:** avoid binding core concepts to one model vendor or agent framework.
2. **Explicit runtime contracts:** documentation does not imply automatic runtime behavior.
3. **Least privilege:** tools, credentials, filesystem access, and delegation are scoped.
4. **Traceability:** decisions, tasks, handoffs, evaluations, and changes are auditable.
5. **Composable architecture:** adopt modules independently; do not require the entire framework.
6. **Human oversight:** define approval gates for consequential, destructive, or externally visible actions.
7. **Secure-by-default:** never commit credentials, private user data, or production secrets.
8. **Interoperability:** use documented schemas and adapters at ecosystem boundaries.

## Repository map

- `core/` — canonical concepts, contracts, and shared standards.
- `agents/` — role definitions, profiles, registries, and lifecycle.
- `orchestration/` — routing, delegation, coordination, handoffs, and recovery.
- `skills/` — reusable capability packages and skill authoring guidance.
- `memory/` — context, memory lifecycle, retrieval, and state.
- `providers/` — provider/model abstraction and adapter guidance.
- `tools/` — tool registry, MCP integration, and permission contracts.
- `workflows/` — reusable workflow patterns and templates.
- `governance/` — security, risk, policy, privacy, and change control.
- `observability/` — events, logs, traces, metrics, and audit.
- `evaluation/` — quality, safety, reliability, and performance evaluation.
- `testing/` — test strategy, fixtures, scenarios, and acceptance criteria.
- `schemas/` — machine-readable configuration and interchange schemas.
- `adapters/` — platform-specific instruction and configuration bridges.
- `templates/` — starter templates for agents, skills, workflows, and policies.
- `examples/` — illustrative architectures and end-to-end scenarios.
- `docs/` — architecture, operations, onboarding, and reference guides.
- `.github/` — contribution guidance and repository automation.

## Important compatibility note

Files such as `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, and `SKILL.md` are recognized only by runtimes that implement their respective conventions. Other Markdown files in this repository are documentation unless a runtime, loader, or adapter explicitly reads them. YAML and JSON files are configuration artifacts only when a consuming tool validates and loads them.

## Getting started

1. Read [the architecture overview](docs/architecture/overview.md).
2. Review [the core principles](core/FOUNDATIONS.md).
3. Read [agent lifecycle](agents/LIFECYCLE.md) and [orchestration overview](orchestration/ORCHESTRATION.md).
4. Select only the modules your runtime can support.
5. Validate configuration against the schemas in `schemas/`.
6. Define security boundaries before connecting tools or credentials.

## Security

See [SECURITY.md](SECURITY.md) and [the security baseline](governance/security/BASELINE.md). Never commit API keys, access tokens, passwords, private keys, production endpoints containing credentials, or personal data.

## Project status

This repository begins as a documentation and configuration framework. It does not itself execute agents, provide a hosted runtime, guarantee provider compatibility, or replace the security controls of an agent platform. Runtime integrations and executable components must be implemented and tested separately.

## License

No license has been selected yet. Until a license is added, all rights are reserved by the repository owner.
