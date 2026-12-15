# Changelog

All material changes to UMAF contracts, schemas, configuration, skills, adapters, and operational guidance are recorded here. Dates use YYYY-MM-DD.

## Unreleased — Repository hardening and operational completeness

### Canonical configuration
- Replaced tutorial-named configuration with canonical agent registry, provider, runtime, and workflow YAML.
- Added JSON Schema contracts for registry, agent, providers, runtime, workflow, task, handoff, tool, memory record, and audit event.
- Added cross-file checks for duplicate agent/provider/step IDs, permission profiles, skill references, workflow agent references, dependency validity, and cycles.

### Complete operating assets
- Added a usable Agent Skill package for structured research.
- Added complete agent role profiles and populated task, handoff, workflow, and architecture-decision records.
- Expanded security, data governance, memory, audit, incident response, operations, evaluation, and runtime adapter procedures.
- Added root context entry points for Codex-compatible AGENTS.md, Claude Code, and Gemini CLI.

### Quality gates
- Repository validation rejects duplicate YAML keys, invalid schemas/configuration, broken local Markdown links, unfinished markers, and configured secret patterns.
- GitHub Actions runs repository validation on main-branch pushes and pull requests.
- Worked scenarios remain distinct from canonical runtime configuration.

### Compatibility and assurance
- Compatibility statements distinguish documentary mapping from schema validation and runtime testing.
- Enterprise readiness is guidance and an evidence model, not a certification or compliance attestation.
- Provider credentials remain environment- or secret-manager-bound and are never stored in repository configuration.

### Scope
- UMAF is a portable framework repository, not a hosted agent runtime.
- Provider and platform behavior must be tested in the consuming runtime.
- No open-source license has been granted.
