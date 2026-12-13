# Universal Multi-Agent Framework (UMAF)

> A comprehensive, enterprise-oriented, provider-neutral framework for designing, documenting, configuring, evaluating, governing, and operating interoperable multi-agent systems.

**Repository:** ZYXCXDX/UMAF · **Visibility:** Private · **Default branch:** main  
**Scope:** Comprehensive + Enterprise-oriented  
**Maturity:** Foundation / evolving reference framework  
**Assurance note:** Not an audit, certification, or compliance attestation.

## Purpose

UMAF organizes the shared knowledge, contracts, configuration conventions, governance practices, and reusable templates needed to design multi-agent systems across model providers and agent runtimes. It separates portable concepts from runtime-specific configuration and executable enforcement.

The framework is deliberately modular. Teams may adopt individual modules while preserving explicit boundaries for identity, permissions, orchestration, memory, tools, evaluation, and operations.

## Core principles

- **Provider-neutral by design:** keep shared concepts independent of one model vendor.
- **Runtime-aware, not runtime-magical:** a file has no operational effect unless a runtime, loader, adapter, or application reads it.
- **Least privilege:** scope tools, credentials, data access, memory, and delegation.
- **Human oversight:** require approval for consequential, destructive, or externally visible actions.
- **Traceability:** record task ownership, handoffs, decisions, evaluations, and changes.
- **Composable adoption:** modules can be adopted independently.
- **Validated configuration:** machine-readable files should have schemas and automated checks.
- **Secure defaults:** never commit secrets, private user data, or production credentials.
- **Evidence-based compatibility:** distinguish documented mappings from schema validation and runtime-tested behavior.

## Architecture map

| Area | Responsibility |
|---|---|
| core/ | Foundations, terminology, conformance, and interoperability |
| agents/ | Agent specifications, roles, lifecycle, registry, and templates |
| orchestration/ | Task contracts, routing, delegation, handoffs, scheduling, and recovery |
| skills/ | Skill governance and authoring templates |
| memory/ | Context, memory governance, retention, and privacy |
| providers/ | Provider abstraction, model capabilities, routing, and failover |
| tools/ | Tool contracts, governance, and MCP integration guidance |
| workflows/ | Workflow specification and design patterns |
| governance/ | Security, access control, risk, data governance, change control, and readiness |
| observability/ | Events, logs, traces, metrics, audit, and service objectives |
| evaluation/ | Quality, safety, reliability, red-team, and performance evaluation |
| testing/ | Test strategy, scenarios, fixtures, and acceptance |
| schemas/ | JSON Schema contracts for portable configuration and interchange |
| config/ | Illustrative YAML configuration examples |
| adapters/ | Platform-specific instruction and configuration bridges |
| templates/ | Starter templates for agents, tasks, handoffs, skills, and ADRs |
| examples/ | Conceptual workflow and system patterns |
| scripts/ | Repository validation utilities |
| docs/ | Architecture, onboarding, operations, and versioning |
| .github/ | Contribution templates and automated validation |

## Start here

1. [Getting started](docs/START_HERE.md)
2. [Architecture overview](docs/architecture/overview.md)
3. [Core foundations](core/FOUNDATIONS.md), [terminology](core/TERMINOLOGY.md), [conformance](core/CONFORMANCE.md), and [interoperability](core/INTEROPERABILITY.md)
4. [Agent specification](agents/AGENT_SPEC.md), [roles](agents/ROLES.md), [lifecycle](agents/LIFECYCLE.md), and [registry](agents/REGISTRY.md)
5. [Orchestration](orchestration/ORCHESTRATION.md), [task contract](orchestration/TASK_CONTRACT.md), [routing](orchestration/ROUTING.md), [handoffs](orchestration/HANDOFF.md), and [recovery](orchestration/FAILURE_RECOVERY.md)
6. [Skill governance](skills/SKILL_GOVERNANCE.md), [memory governance](memory/MEMORY_GOVERNANCE.md), and [provider abstraction](providers/PROVIDER_ABSTRACTION.md)
7. [Tool contract](tools/TOOL_CONTRACT.md), [tool policy](tools/TOOLS_POLICY.md), and [MCP guidance](tools/MCP_GUIDANCE.md)
8. [Security baseline](governance/security/BASELINE.md), [access control](governance/ACCESS_CONTROL.md), and [enterprise readiness](governance/ENTERPRISE_READINESS.md)

## Configuration and validation

Examples live in config/ and schemas/. They are illustrative and must be adapted to the consuming runtime. Credentials must be injected from an approved secret manager or environment; they must never be committed.

Install development dependencies and run:

```bash
python -m pip install -r requirements-dev.txt
python scripts/validate_repo.py
```

The GitHub Actions workflow in .github/workflows/validate.yml validates JSON/YAML syntax, selected schema contracts, and configured secret patterns. This does not test runtime behavior or certify security.

## Compatibility model

UMAF distinguishes conceptual, documentary, schema-level, adapter-level, runtime-tested, and operationally verified portability. A matching filename does not guarantee matching discovery behavior. AGENTS.md, CLAUDE.md, GEMINI.md, and SKILL.md are recognized only by runtimes that implement their respective conventions.

See [adapter compatibility](adapters/COMPATIBILITY.md) and the [compatibility matrix](adapters/COMPATIBILITY_MATRIX.md). Every compatibility claim should name the target version and evidence.

## Enterprise-oriented scope

The repository includes governance guidance for security, access control, data classification, risk management, change control, memory retention, observability, evaluation, incident readiness, and operational resilience. These documents are design guidance and starter controls. A consuming organization must implement, verify, and continuously operate the controls in its own environment.

UMAF is **not** a certification, audit opinion, legal interpretation, or guarantee of compliance with any regulation or security framework.

## Security

Read [SECURITY.md](SECURITY.md) and the [security baseline](governance/security/BASELINE.md). Never commit API keys, access tokens, passwords, private keys, personal data, or credential-bearing URLs. Use placeholders and environment-variable references in examples.

## Project status and non-goals

UMAF currently provides documentation, schemas, examples, validation utilities, and starter conventions. It is not itself an agent runtime, hosted orchestration service, model gateway, or permission enforcement engine. Provider integrations and executable orchestration must be implemented and tested in the consuming system.

## License

No open-source license has been selected. Unless and until a license is added, all rights are reserved by the repository owner.
