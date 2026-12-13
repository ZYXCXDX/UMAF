#!/usr/bin/env python3
"""Validate UMAF JSON/YAML configuration examples and selected contracts.

This script checks syntax and schema shape only. It does not prove that a target
agent runtime enforces permissions, policies, or workflow behavior.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

try:
    import yaml
    from jsonschema import Draft202012Validator
except ImportError as exc:
    print(f"Missing development dependency: {exc}. Install requirements-dev.txt.", file=sys.stderr)
    raise SystemExit(2)

ERRORS: list[str] = []


def fail(path: Path, message: str) -> None:
    ERRORS.append(f"{path.relative_to(ROOT)}: {message}")


def load_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        fail(path, f"invalid JSON: {exc}")
        return None


def main() -> int:
    json_files = sorted(ROOT.rglob("*.json"))
    yaml_files = sorted([*ROOT.rglob("*.yaml"), *ROOT.rglob("*.yml")])

    for path in json_files:
        if any(part in {".git", ".venv", "node_modules"} for part in path.parts):
            continue
        load_json(path)

    yaml_data = {}
    for path in yaml_files:
        if any(part in {".git", ".venv", "node_modules"} for part in path.parts):
            continue
        try:
            yaml_data[path] = yaml.safe_load(path.read_text(encoding="utf-8"))
        except Exception as exc:
            fail(path, f"invalid YAML: {exc}")

    agent_schema_path = ROOT / "schemas" / "agent.schema.json"
    agent_schema = load_json(agent_schema_path) if agent_schema_path.exists() else None
    registry_path = ROOT / "config" / "agent-registry.example.yaml"
    registry = yaml_data.get(registry_path)

    if agent_schema and isinstance(registry, dict):
        validator = Draft202012Validator(agent_schema)
        agents = registry.get("agents", [])
        if not isinstance(agents, list):
            fail(registry_path, "agents must be an array")
        else:
            for index, agent in enumerate(agents):
                for error in validator.iter_errors(agent):
                    fail(registry_path, f"agents[{index}] {'.'.join(map(str, error.path))}: {error.message}")

    secret_patterns = [
        re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
        re.compile(r"(?i)(?:api[_-]?key|access[_-]?token|secret)\s*[:=]\s*['\"][A-Za-z0-9_\-]{24,}"),
        re.compile(r"\bsk-[A-Za-z0-9]{24,}\b"),
    ]
    text_files = [*ROOT.rglob("*.md"), *json_files, *yaml_files]
    for path in text_files:
        if any(part in {".git", ".venv", "node_modules"} for part in path.parts):
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for pattern in secret_patterns:
            if pattern.search(content):
                fail(path, "possible hard-coded secret detected; verify and replace with a placeholder")

    if ERRORS:
        print("UMAF validation failed:")
        for error in ERRORS:
            print(f"- {error}")
        return 1

    print(f"UMAF validation passed: {len(json_files)} JSON and {len(yaml_files)} YAML files parsed.")
    print("Agent registry entries conform to schemas/agent.schema.json.")
    print("No configured secret-pattern matches were detected.")
    print("Note: syntax/schema validation is not runtime or security certification.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
