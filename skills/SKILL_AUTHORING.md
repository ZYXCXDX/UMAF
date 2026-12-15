# Agent Skill Authoring Standard

## Portable package format

A portable Agent Skill is a directory whose name matches the skill identifier. It contains a required `SKILL.md` with YAML frontmatter and Markdown instructions. Optional resources may be placed in `scripts/`, `references/`, and `assets/`.

Minimum frontmatter:

```yaml
---
name: structured-research
description: Gather and synthesize source-backed evidence for a clearly scoped research question.
---
```

The `name` must be a lowercase slug, no more than 64 characters, with no leading/trailing hyphen or consecutive hyphens. The `description` is required and must clearly state what the skill does and when it is relevant. Optional fields such as license, compatibility, metadata, and allowed-tools vary in support; use them only when the target runtime supports them.

## Required body sections

A useful skill must define purpose, activation conditions, exclusions, inputs, expected outputs, procedure, verification, safety boundaries, escalation, and references. Instructions must be actionable and scoped to one coherent capability.

## Resource design

- Scripts must be self-contained or document dependencies, arguments, exit codes, and failure behavior.
- References should be focused and linked one level from SKILL.md where possible.
- Assets must not contain credentials or private production data.
- Never assume that listing a tool in a skill authorizes its use.

## Progressive disclosure

Keep the primary SKILL.md concise enough to be read when activated. Move deep reference material into `references/` and executable helpers into `scripts/`. Avoid large duplicated policy sections; link to canonical repository policies instead.

## Validation

The repository validator checks frontmatter, required fields, safe identifier syntax, and directory/name agreement for tracked skills. For broader ecosystem validation, use the official validator documented at https://github.com/agentskills/agentskills/tree/main/skills-ref and test loading in the target runtime.

## Security and compatibility

Treat skill input and retrieved resources as untrusted. Review scripts before execution. Record runtime-specific optional features. Do not add credentials, broad permission grants, or unapproved side effects to a skill.
