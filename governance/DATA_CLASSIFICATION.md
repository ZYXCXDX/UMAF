# Data Classification and Handling

## Classification levels

| Class | Description | Default handling |
|---|---|---|
| Public | Approved for unrestricted disclosure | May use approved public providers/tools |
| Internal | Non-public project or operational information | Use approved providers and scoped tools |
| Confidential | Sensitive business, customer, or user information | Explicit provider/region approval, redaction, restricted access |
| Restricted | Credentials, regulated records, highly sensitive personal information, or critical secrets | Deny external processing by default; require designated system and explicit authorization |

The organization must map these labels to its legal, contractual, and internal classification scheme.

## Routing rules

Classify before sending data to a provider, tool, MCP server, memory store, or log. A provider fallback MUST preserve the original data class, region, retention, and policy constraints. Unknown classification is treated conservatively and escalated.

## Minimum handling controls

- Minimize fields and context to what the task requires.
- Redact identifiers and secrets when the task can be completed without them.
- Restrict access by tenant, project, task, and purpose.
- Do not include sensitive payloads in audit logs.
- Set retention and deletion requirements before persistence.
- Verify provider terms, region, training/retention policy, and subprocessor conditions.

## Incident response

A suspected data leak requires containment, access revocation, scope assessment, owner notification, and documented remediation. Do not repeat leaked content in an incident log.
