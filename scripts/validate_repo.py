#!/usr/bin/env python3
"""Validate UMAF JSON/YAML, canonical configuration, skills, and local links."""
from __future__ import annotations
import argparse
import json
import os
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
ERRORS = []

try:
    import yaml
    from jsonschema import Draft202012Validator, FormatChecker
    from yaml.constructor import ConstructorError
except ImportError as exc:
    print(f"Missing dependency: {exc}", file=sys.stderr)
    raise SystemExit(2)


class UniqueLoader(yaml.SafeLoader):
    pass


def construct_mapping(loader, node, deep=False):
    result = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if key in result:
            raise ConstructorError("mapping", node.start_mark, f"duplicate key: {key!r}", key_node.start_mark)
        result[key] = loader.construct_object(value_node, deep=deep)
    return result


UniqueLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, construct_mapping)


def fail(path, message):
    try:
        name = path.relative_to(ROOT).as_posix()
    except ValueError:
        name = str(path)
    ERRORS.append(f"{name}: {message}")


def read_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        fail(path, f"invalid JSON: {exc}")
        return None


def read_yaml(path):
    try:
        return yaml.load(path.read_text(encoding="utf-8"), Loader=UniqueLoader)
    except Exception as exc:
        fail(path, f"invalid YAML: {exc}")
        return None


def validate(schema, data, path):
    if not isinstance(schema, dict) or data is None:
        fail(path, "missing schema or data")
        return
    try:
        Draft202012Validator.check_schema(schema)
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        for error in validator.iter_errors(data):
            field = ".".join(str(part) for part in error.path) or "$"
            fail(path, f"{field}: {error.message}")
    except Exception as exc:
        fail(path, f"schema validation error: {exc}")


def validate_skill(path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        fail(path, "SKILL.md must start with YAML frontmatter")
        return None
    end = text.find("\n---\n", 4)
    if end < 0:
        fail(path, "frontmatter is not closed")
        return None
    try:
        meta = yaml.load(text[4:end], Loader=UniqueLoader)
    except Exception as exc:
        fail(path, f"invalid skill frontmatter: {exc}")
        return None
    name = meta.get("name") if isinstance(meta, dict) else None
    description = meta.get("description") if isinstance(meta, dict) else None
    if not isinstance(name, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or len(name) > 64:
        fail(path, "invalid skill name")
        return None
    if name != path.parent.name:
        fail(path, "skill name must match the package directory")
    if not isinstance(description, str) or len(description.strip()) < 20:
        fail(path, "skill description is missing or too short")
    if len(text) < 500:
        fail(path, "skill procedure is incomplete")
    for heading in ("## Purpose", "## Inputs", "## Procedure", "## Output contract", "## Safety"):
        if heading.lower() not in text.lower():
            fail(path, f"missing section {heading}")
    return name


def validate_workflow_graph(document, path, agent_ids):
    workflow = document.get("workflow", {})
    steps = workflow.get("steps", [])
    ids = [step.get("step_id") for step in steps]
    if len(ids) != len(set(ids)):
        fail(path, "workflow step IDs must be unique")
    known = set(ids)
    graph = {}
    for step in steps:
        sid = step.get("step_id")
        graph[sid] = step.get("depends_on", [])
        if step.get("agent_id") not in agent_ids:
            fail(path, f"unknown agent on step {sid}")
        for dependency in graph[sid]:
            if dependency not in known:
                fail(path, f"unknown dependency {dependency} on step {sid}")
            if dependency == sid:
                fail(path, f"step {sid} depends on itself")
    visiting, visited = set(), set()
    def visit(node):
        if node in visiting:
            fail(path, f"dependency cycle at {node}")
            return
        if node in visited:
            return
        visiting.add(node)
        for dependency in graph.get(node, []):
            if dependency in graph:
                visit(dependency)
        visiting.remove(node)
        visited.add(node)
    for node in graph:
        visit(node)
    for required in workflow.get("completion", {}).get("required_steps", []):
        if required not in known:
            fail(path, f"completion references unknown step {required}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--require-provider-env", action="store_true")
    args = parser.parse_args()

    json_files = list(ROOT.rglob("*.json"))
    yaml_files = list(ROOT.rglob("*.yaml")) + list(ROOT.rglob("*.yml"))
    md_files = list(ROOT.rglob("*.md"))
    json_files = [p for p in json_files if not any(x in p.parts for x in (".git", ".venv", "node_modules"))]
    yaml_files = [p for p in yaml_files if not any(x in p.parts for x in (".git", ".venv", "node_modules"))]
    md_files = [p for p in md_files if not any(x in p.parts for x in (".git", ".venv", "node_modules"))]

    json_data = {}
    yaml_data = {}
    for path in json_files:
        json_data[path] = read_json(path)
    for path in yaml_files:
        yaml_data[path] = read_yaml(path)

    for path, schema in json_data.items():
        if path.name.endswith(".schema.json") and isinstance(schema, dict):
            try:
                Draft202012Validator.check_schema(schema)
            except Exception as exc:
                fail(path, f"invalid JSON Schema: {exc}")

    config_map = {
        "agent-registry.yaml": "registry.schema.json",
        "providers.yaml": "providers.schema.json",
        "runtime.yaml": "runtime.schema.json",
        "workflow.yaml": "workflow.schema.json"
    }
    config = {}
    for name, schema_name in config_map.items():
        path = ROOT / "config" / name
        schema_path = ROOT / "schemas" / schema_name
        if not path.exists():
            fail(path, "canonical configuration file is missing")
            continue
        config[name] = yaml_data.get(path)
        validate(json_data.get(schema_path), config[name], path)

    skill_names = set()
    for skill_file in (ROOT / "skills").glob("*/SKILL.md"):
        name = validate_skill(skill_file)
        if name:
            skill_names.add(name)

    registry_path = ROOT / "config" / "agent-registry.yaml"
    registry = config.get("agent-registry.yaml")
    agent_ids = set()
    permission_profiles = {}
    if isinstance(registry, dict):
        details = registry.get("registry", {})
        permission_profiles = details.get("permission_profiles", {})
        agents = registry.get("agents", [])
        for agent in agents:
            validate(json_data.get(ROOT / "schemas" / "agent.schema.json"), agent, registry_path)
            agent_id = agent.get("agent_id")
            if agent_id in agent_ids:
                fail(registry_path, f"duplicate agent ID {agent_id}")
            agent_ids.add(agent_id)
            if agent.get("permission_profile") not in permission_profiles:
                fail(registry_path, f"unknown permission profile on {agent_id}")
            for skill in agent.get("skills", []):
                if skill not in skill_names:
                    fail(registry_path, f"missing skill {skill!r} referenced by {agent_id}")
        if details.get("default_permission_profile") not in permission_profiles:
            fail(registry_path, "default permission profile is undefined")

    providers_path = ROOT / "config" / "providers.yaml"
    providers_doc = config.get("providers.yaml")
    if isinstance(providers_doc, dict):
        providers = providers_doc.get("providers", [])
        ids = [item.get("provider_id") for item in providers]
        if len(ids) != len(set(ids)):
            fail(providers_path, "provider IDs must be unique")
        for item in providers:
            fallback = item.get("fallback_provider_id")
            if fallback and fallback not in ids:
                fail(providers_path, f"unknown fallback provider {fallback}")
            if item.get("enabled") and not item.get("data_handling", {}).get("approved"):
                fail(providers_path, f"enabled provider {item.get('provider_id')} is not approved")
            if args.require_provider_env and item.get("enabled"):
                for field in ("base_url_env", "api_key_env", "model_id_env", "region_env"):
                    env_name = item.get(field)
                    if env_name and not os.environ.get(env_name):
                        fail(providers_path, f"missing environment variable {env_name}")

    workflow_path = ROOT / "config" / "workflow.yaml"
    workflow_doc = config.get("workflow.yaml")
    if isinstance(workflow_doc, dict):
        validate_workflow_graph(workflow_doc, workflow_path, agent_ids)

    obsolete = [
        ROOT / "agents" / "registry.example.yaml",
        ROOT / "config" / "agent-registry.example.yaml",
        ROOT / "config" / "providers.example.yaml",
        ROOT / "config" / "runtime.example.yaml",
        ROOT / "config" / "workflow.example.yaml"
    ]
    for path in obsolete:
        if path.exists():
            fail(path, "duplicate/example configuration; use canonical config files")

    link_re = re.compile(r"\]\(([^)]+)\)")
    marker_re = re.compile(r"^\s*(TODO|TBD|FIXME|COMING SOON|PLACEHOLDER)(\b|:)", re.IGNORECASE)
    for path in md_files:
        text = path.read_text(encoding="utf-8")
        if not text.strip() or len(text.strip()) < 120:
            fail(path, "empty or incomplete Markdown content")
        for line_number, line in enumerate(text.splitlines(), 1):
            if marker_re.search(line):
                fail(path, f"unfinished marker at line {line_number}")
        for match in link_re.finditer(text):
            target = match.group(1).strip().split()[0].strip("<>")
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc or target.startswith("#"):
                continue
            if parsed.path:
                target_path = (path.parent / unquote(parsed.path)).resolve()
                if target_path.is_dir():
                    target_path = target_path / "README.md"
                if not target_path.exists():
                    fail(path, f"broken local link: {target}")

    secret_patterns = [
        re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
        re.compile(r"(?i)(?:api[_-]?key|access[_-]?token|client_secret)\s*[:=]\s*[A-Za-z0-9_-]{24,}"),
        re.compile(r"\bsk-[A-Za-z0-9]{24,}\b")
    ]
    for path in md_files + json_files + yaml_files:
        text = path.read_text(encoding="utf-8")
        for pattern in secret_patterns:
            if pattern.search(text):
                fail(path, "possible hard-coded secret")

    if ERRORS:
        print("UMAF validation failed:")
        for message in sorted(set(ERRORS)):
            print(f"- {message}")
        return 1

    print(f"UMAF validation passed: {len(json_files)} JSON, {len(yaml_files)} YAML, and {len(md_files)} Markdown files checked.")
    print(f"Validated {len(agent_ids)} agent profiles, {len(skill_names)} Agent Skills, and all workflow references.")
    print("Local Markdown links resolved; no unfinished markers or configured secret-pattern matches.")
    print("Repository validation is not runtime execution or security certification.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
