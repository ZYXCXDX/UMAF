# Tool Contract

Every tool exposed to an agent should have a documented contract.

## Required metadata
- Stable tool identifier and version
- Purpose and publisher/owner
- Input schema and validation rules
- Output schema and error model
- Required permissions and data scopes
- Side effects and reversibility
- Network/filesystem access
- Timeout and retry behavior
- Audit requirements
- Human approval requirements

## Invocation rules
Validate arguments before execution and validate results before using them. Apply rate limits and idempotency controls where appropriate. Do not expose credentials in tool descriptions or outputs.

## Risk tiers
Classify tools by their possible impact. Read-only retrieval is different from file modification, code execution, publishing, financial activity, or external communication. Higher-impact actions require stronger controls.
