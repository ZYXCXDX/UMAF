# Claude Code Adapter

## Purpose

Claude Code provides persistent project context, skills, subagents, hooks, and MCP integrations. UMAF keeps core contracts portable while using Claude Code's native configuration for enforcement and runtime behavior.

## Instruction mapping

- Keep repository-wide guidance in root `AGENTS.md`.
- Claude Code documentation describes `CLAUDE.md` as its primary persistent project context and documents supported use of `AGENTS.md` in place of `CLAUDE.md`.
- Avoid duplicating the full instruction set in both files. If CLAUDE.md is added, make precedence and imports explicit.
- Keep detailed policies in UMAF modules and import/reference them only where the runtime supports the chosen mechanism.

## Capabilities mapping

| UMAF concept | Claude Code feature |
|---|---|
| Project instructions | CLAUDE.md / supported AGENTS.md use |
| Reusable procedures | Skills |
| Specialized workers | Subagents / agent teams where enabled |
| Deterministic lifecycle controls | Hooks |
| External tools and context | MCP |
| Permission enforcement | Native permission and sandbox settings |

A skill teaches a procedure; it does not automatically authorize every tool mentioned in that procedure. Use native permission controls for authorization.

## Validation procedure

1. Confirm which instruction files load and inspect the resulting context.
2. Confirm skill directories, frontmatter, and invocation behavior.
3. Inspect configured subagents and tool permissions.
4. Test hooks in an isolated workspace.
5. Verify MCP server identity, requested permissions, and tool side effects.
6. Test denial behavior as well as successful operation.

## Official documentation

- https://code.claude.com/docs/en/how-claude-code-works
- https://code.claude.com/docs/en/overview

## Compatibility status

Official documentation reviewed on 2026-12-16. No Claude Code runtime execution is claimed by this repository.
