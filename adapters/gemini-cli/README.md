# Gemini CLI Adapter Notes

This adapter documents a mapping from UMAF concepts to Gemini CLI conventions.

## Instruction mapping
- Use GEMINI.md for Gemini CLI-specific project context where supported.
- Keep shared concepts in UMAF core documentation and map them explicitly.
- Store tool and MCP configuration using supported Gemini CLI configuration mechanisms.
- Treat skill discovery and command behavior as version-dependent unless verified.

## Validation
Verify instruction loading, nested project context, tool availability, MCP behavior, model selection, and policy enforcement against the exact installed CLI version.

## Limitations
A GEMINI.md file does not automatically make all UMAF contracts executable. Runtime controls remain the responsibility of Gemini CLI and the surrounding environment.
