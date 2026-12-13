#!/usr/bin/env python3
"""Validate UMAF JSON/YAML examples and selected configuration contracts.

This checks syntax and declared schema shape only. It does not prove that a
target agent runtime enforces permissions, policies, or workflow behavior.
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
    excluded = {".git", ".venv", "node_modules", "__pycache__"}
    json_files = sorted(p for p in ROOT.rglob("*.json") if not excluded.intersection(p.parts))
    yaml_files = sorted(
        p for pattern in ("*.yaml", "*.yml")
        for p in ROOT.rglob(pattern)
        if not excluded.intersection(p.parts)
    )

    json_data = {path: load_json(path) for path in json_files}
    yaml_data = {}
    for path in yaml_files:
        try:
            yaml_data[path] = yaml.safe_load(path.read_text(encoding="utf-8"))
        except Exception as exc:
            fail(path, f"invalid YAML: {exc}")

    schema_path = ROOT / "schemas" / "agent.schema.json"
    schema = json_data.get(schema_path)
    if schema:
        validator = Draft202012Validator(schema)
        registries = [
            ROOT / "config" / "agent-registry.example.yaml",
            ROOT / "agents" / "registry.example.yaml",
        ]
        for registry_path in registries:
            registry = yaml_data.get(registry_path)
            if registry is None:
                continue
            if not isinstance(registry, dict):
                fail(registry_path, "registry document must be an object")
                continue
            agents = registry.get("agents", [])
            if not isinstance(agents, list):
                fail(registry_path, "agents must be an array")
                continue
            for index, agent in enumerate(agents):
                for error in validator.iter_errors(agent):
                    location = ".".join(map(str, error.path))
                    fail(registry_path, f"agents[{index}] {location}: {error.message}")

    secret_patterns = [
        re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
        re.compile(r"(?i)(?:api[_-]?key|access[_-]?token|secret)\s*[:=]\s*['\"][A-Za-z0-9_\-]{24,}"),
        re.compile(r"\bsk-[A-Za-z0-9]{24,}\b"),
    ]
    text_files = sorted({*ROOT.rglob("*.md"), *json_files, *yaml_files})
    for path in text_files:
        if excluded.intersection(path.parts):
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
    print("Agent registry examples conform to schemas/agent.schema.json where present.")
    print("No configured secret-pattern matches were detected.")
    print("Note: syntax/schema validation is not runtime or security certification.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
