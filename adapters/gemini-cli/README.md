# Gemini CLI Adapter

## Purpose

Gemini CLI provides hierarchical model context through GEMINI.md by default and supports a configurable context filename. UMAF provides root GEMINI.md as an entry point that imports the shared AGENTS.md rules.

## Context mapping

- `GEMINI.md` is the default context filename.
- Context may be sourced from global and workspace locations and, depending on settings/version, more specific directories.
- Gemini CLI supports importing additional Markdown context using its documented import syntax.
- Context discovery is separate from loading arbitrary UMAF Markdown files. A module document is not automatically active unless it is imported or explicitly read.

## Configuration mapping

Use Gemini CLI's native settings for model selection, tool approval, sandboxing, MCP servers, allowed tools, and context filename. The repository's `config/*.yaml` files require an adapter or consumer application; they are not native Gemini CLI settings.

## Validation procedure

1. Run Gemini CLI from the UMAF root and inspect loaded context using its supported context command.
2. Confirm the root GEMINI.md import resolves AGENTS.md.
3. Verify nested context behavior in a controlled test directory.
4. Inspect MCP server and tool permissions before enabling them.
5. Test a denied operation to confirm authorization is enforced by runtime settings.

## Official documentation

- https://geminicli.com/docs/cli/gemini-md/
- https://github.com/google-gemini/gemini-cli/blob/main/docs/reference/configuration.md

## Compatibility status

Official documentation reviewed on 2026-12-16. No Gemini CLI runtime execution is claimed by this repository.
