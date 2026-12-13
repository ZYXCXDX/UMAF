# Coding Agent Compatibility

This adapter area documents how UMAF concepts map to coding assistants and repository-aware agents.

## Common instruction files
- `AGENTS.md`: supported by coding agents that implement the AGENTS.md convention.
- `CLAUDE.md`: Claude Code instruction convention.
- `GEMINI.md`: Gemini CLI instruction convention.

## Mapping guidance
Keep canonical policy and project knowledge in portable UMAF documentation. Generate or maintain native instruction files as thin, platform-specific entry points. Avoid copying large policy bodies into multiple files; link to canonical sources when the runtime can access them.

## Verification
For each platform, document instruction discovery order, nested-file behavior, supported frontmatter, skill loading, tool configuration, and tested version. Verify against current official documentation before asserting support.
