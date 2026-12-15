# Runtime Compatibility Matrix

This matrix records current documentation mappings. It does not claim that a runtime was installed or executed in this repository environment.

| Runtime | Native instruction entry | Skills | Tool/MCP configuration | Current evidence |
|---|---|---|---|---|
| OpenAI Codex | AGENTS.md and scoped instruction files | Verify Agent Skills support for the installed build | Codex configuration, approval, and sandbox controls | Official docs reviewed; runtime not tested here |
| Claude Code | CLAUDE.md; supported AGENTS.md use | Skill packages and supported metadata | Native permissions, hooks, and MCP configuration | Official docs reviewed; runtime not tested here |
| Gemini CLI | GEMINI.md by default; configurable context filename | Verify skill support for the installed build | Gemini CLI settings and MCP configuration | Official docs reviewed; runtime not tested here |
| Other coding agents | Depends on implementation | Verify Agent Skills compatibility | Native tool and MCP support | No generic runtime claim |

## Source references

- Codex instruction files: https://learn.chatgpt.com/docs/agent-configuration/agents-md
- Claude Code context and behavior: https://code.claude.com/docs/en/how-claude-code-works
- Gemini CLI context: https://geminicli.com/docs/cli/gemini-md/
- Agent Skills specification: https://agentskills.io/specification
- MCP specification: https://modelcontextprotocol.io/specification/

## Verification record

When a runtime is tested, add a dated record with product/version, OS, configuration, test steps, expected result, actual result, and evidence link. Until then, retain “official documentation reviewed; runtime not tested.”
