# Skill Authoring Guide

## Purpose
A skill packages reusable instructions and supporting resources for a capability. Follow the target runtime's skill discovery and metadata requirements.

## Portability
The Agent Skills convention uses a `SKILL.md` file with defined frontmatter and a skill directory. Do not assume every platform implements the same specification or optional features. Verify the current specification and runtime support before relying on it.

## Recommended contents
- Clear skill name and purpose
- When to use / when not to use
- Inputs and expected outputs
- Step-by-step procedure
- Safety constraints and approval gates
- References to supporting files
- Optional scripts with documented dependencies
- Test cases and version history

## Quality checklist
Keep skills focused, avoid duplicating global instructions, declare dependencies, minimize permissions, and test examples. A skill description should help an agent decide when the skill is relevant.
