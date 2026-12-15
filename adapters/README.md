# Runtime and Platform Adapters

Adapters translate UMAF's portable concepts into a target runtime's actual instruction discovery, skill loading, tool configuration, model/provider interface, state handling, and approval mechanisms.

## Adapter package requirements

Every adapter must document:
1. Target product, version range, and date last checked.
2. Native instruction files and discovery precedence.
3. Scope rules for root, parent, nested, and global instructions.
4. Skill format, discovery directories, and supported optional metadata.
5. Tool and MCP configuration formats and permission boundaries.
6. Provider selection, structured output, streaming, and failure semantics.
7. Human approval, sandbox, cancellation, and audit behavior.
8. Unsupported UMAF concepts and any lossy translation.
9. A repeatable conformance test and evidence record.

## Repository adapters

- [Codex](codex/README.md) — AGENTS.md instruction discovery and project context.
- [Claude Code](claude-code/README.md) — CLAUDE.md, AGENTS.md interoperability, skills, hooks, subagents, and MCP.
- [Gemini CLI](gemini-cli/README.md) — GEMINI.md context hierarchy, imports, and settings.
- [General coding agents](coding-agents/README.md) — cross-runtime implementation checklist.

## Compatibility evidence

The [compatibility matrix](COMPATIBILITY_MATRIX.md) is intentionally conservative. A documented file mapping is not a runtime test. A row may be marked runtime-tested only after the named version has passed the defined tests.

## Security

Adapters MUST NOT translate a portable requirement into a weaker permission model without an explicit, reviewed exception. Prompt instructions are not an access-control system.
