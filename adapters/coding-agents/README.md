# Cross-Runtime Coding Agent Integration

## Integration model

Coding agents differ in instruction discovery, context limits, tool permissions, skill loading, file-edit behavior, and approval semantics. UMAF defines a portable contract and requires an explicit adapter for each runtime.

## Common entry points

| Convention | Typical purpose | Important limitation |
|---|---|---|
| AGENTS.md | Repository/directory working instructions in compatible agents | Discovery order and inheritance vary |
| CLAUDE.md | Claude Code project context | Claude-specific loading semantics |
| GEMINI.md | Gemini CLI context | Gemini-specific hierarchy and import syntax |
| SKILL.md | Agent Skills package entry | Only compatible runtimes load the skill package |
| MCP | External tool/context protocol | Server tools remain separate trust boundaries |

## Adapter implementation checklist

1. Establish the runtime version and official documentation.
2. Test which instruction files are discovered and in what order.
3. Map roles, agent profiles, skills, tools, and workflows.
4. Configure permissions outside natural-language instructions.
5. Translate task/handoff state to native runtime state or a durable store.
6. Implement provider capability checks, timeout, cancellation, and fallback.
7. Add tracing, redaction, and audit events.
8. Test unauthorized tool use, prompt injection, malformed output, and partial failure.
9. Record unsupported features and lossy mappings.
10. Publish the adapter's compatibility level and test evidence.

## Portable fallback behavior

If a runtime lacks a feature, the adapter must implement it outside the model, degrade safely with an explicit limitation, or reject the workflow. It must not silently remove security, approval, or data-governance requirements.

## References

- https://agents.md/
- https://agentskills.io/specification
- https://modelcontextprotocol.io/specification/
