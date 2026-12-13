# Claude Code Adapter Notes

This adapter directory documents a mapping from UMAF concepts to Claude Code conventions. It is a compatibility guide, not an assertion that every UMAF document is automatically loaded.

## Instruction mapping
- Use CLAUDE.md for Claude Code-specific project instructions.
- Keep portable repository guidance in AGENTS.md only where the target tool supports it or where maintainers want a shared reference.
- Use the skill directory and metadata conventions supported by the installed Claude Code version.
- Keep settings and permission configuration in the platform's supported configuration files.

## Required checks
Verify instruction discovery, scope/inheritance, skill loading, tool permissions, MCP configuration, and behavior against the exact installed version.

## Limitations
The mapping must be updated as Claude Code evolves. Do not copy secrets into project instruction files.
