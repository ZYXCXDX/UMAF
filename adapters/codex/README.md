# OpenAI Codex Adapter

## Purpose

Codex supports repository-aware project instructions through the AGENTS.md convention. UMAF uses root AGENTS.md as the canonical repository instruction set and keeps detailed domain contracts in module files.

## Instruction mapping

- Root `AGENTS.md` provides repository-wide working agreements.
- Nested `AGENTS.md` files may narrow guidance for a directory; add them only when instructions genuinely differ.
- Keep long reference content in module documentation and link from AGENTS.md rather than loading the entire framework as session instructions.
- Codex supports configured fallback filenames; arbitrary Markdown files are not automatically instruction files.

## Operational configuration

Use Codex's own configuration for sandboxing, approval policy, project trust, model selection, and tool access. Never encode authorization as prose alone. UMAF YAML files are domain configuration for a consuming adapter, not native Codex configuration unless translated.

## Validation procedure

1. Start Codex from the repository root.
2. Ask it to identify active instruction sources.
3. Run a task in a nested directory and verify applicable instructions.
4. Inspect approval and sandbox behavior before allowing write or network tools.
5. Confirm an unapproved external side effect is denied.

## Official documentation

https://learn.chatgpt.com/docs/agent-configuration/agents-md

## Compatibility status

Official documentation reviewed on 2026-12-16. No Codex runtime execution is claimed by this repository.
