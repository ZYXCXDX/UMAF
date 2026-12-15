# Contributing to UMAF

## Contribution principles

Contributions should improve correctness, clarity, interoperability, security, operational usefulness, or maintainability. Prefer a complete, tested change over adding more files or terminology.

## Before editing

1. Read the applicable instructions in `AGENTS.md` and the module contract.
2. Identify the source of truth, dependent schemas/configuration, and existing references.
3. Check whether a similar concept already exists. Extend the canonical file instead of creating a duplicate.
4. Define acceptance criteria and compatibility impact.

## Documentation requirements

- Write canonical technical documentation in clear English.
- Define unfamiliar terms and abbreviations on first use.
- Use normative keywords only as defined by `core/FOUNDATIONS.md`.
- State assumptions, failure behavior, permissions, and data boundaries.
- Include complete procedures and realistic outcomes; avoid empty headings and placeholder-only files.
- Use relative links and update all references when a file is renamed.
- Mark runtime-specific behavior and cite the target platform's official documentation.

## Schema and configuration requirements

- Use JSON Schema Draft 2020-12 for canonical JSON contracts.
- Keep canonical configuration under `config/`; keep schemas under `schemas/`.
- Keep provider credentials outside the repository.
- Update the validator whenever a new canonical config or schema is introduced.
- Validate every canonical configuration document against its schema.

## Agent Skills

A portable skill is a directory containing a `SKILL.md` file with valid YAML frontmatter. The `name` must match the directory name. Keep skills focused, document inputs/outputs and safety controls, and verify compatibility with the target runtime.

## Pull requests

Use the repository pull request template. Include purpose, affected modules, compatibility and migration notes, validation evidence, security/privacy impact, and known limitations. Do not claim runtime validation when only static checks were run.

## Commit hygiene

Use descriptive commit messages, keep unrelated changes separate where possible, and never include secrets, generated caches, private user data, or derivable binaries.
