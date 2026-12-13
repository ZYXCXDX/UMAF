# Agent Registry

The registry is the discoverable catalog of agent definitions.

## Recommended record fields
- `agent_id`: stable unique identifier
- `display_name`
- `role_ids`
- `profile_path`
- `version`
- `status`
- `runtime_adapter`
- `capability_tags`
- `data_access_classes`
- `tool_permission_profile`
- `evaluation_profile`
- `owner`

## Registry rules
Identifiers MUST remain stable across display-name changes. Retired entries SHOULD remain discoverable for historical traceability but MUST NOT receive new tasks. Registry consumers must validate entries before use.
