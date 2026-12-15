# UMAF Context for Claude Code

@./AGENTS.md

## Claude Code-specific guidance

- Use AGENTS.md as the shared repository rule set imported by this file.
- Keep detailed domain contracts in their canonical module documents; read only the relevant files for the current task.
- Use Claude Code's native permission and sandbox settings to enforce tool access. This file does not grant tool authority.
- Review skill packages under skills/ and invoke only those relevant to the task.
- Confirm active context, allowed tools, hooks, subagents, and MCP server permissions before writes or external operations.
- Never place credentials in project instructions, prompts, skill files, memory, or logs.
- After editing documentation, schemas, or canonical configuration, run `python scripts/validate_repo.py`.
