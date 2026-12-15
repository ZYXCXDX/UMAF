# UMAF Context for Gemini CLI

@./AGENTS.md

## Gemini CLI-specific working guidance

- This file is the Gemini CLI entry point for repository context. The imported AGENTS.md carries shared project rules.
- Before changing a provider adapter, verify the current Gemini CLI version and official context/tool configuration documentation.
- Do not assume a generic UMAF YAML file is directly consumed by Gemini CLI. Translate it through an explicit adapter or loader.
- Keep provider credentials in environment variables or a secret manager. Never place secret values in GEMINI.md, committed settings, or skill files.
- For repository edits, run `python scripts/validate_repo.py` after modifying documentation, schemas, or configuration.
