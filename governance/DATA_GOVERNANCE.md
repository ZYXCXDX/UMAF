# Data Governance

## Data handling objectives
Collect and expose only data necessary for the task. Define classification, ownership, purpose, access, retention, deletion, and permitted processing locations.

## Suggested classification levels
- **Public:** approved for unrestricted disclosure.
- **Internal:** non-public operational information.
- **Confidential:** sensitive business, project, or customer information.
- **Restricted:** credentials, regulated data, highly sensitive personal data, or material that requires exceptional handling.

Classification labels are illustrative; adopt the taxonomy required by the organization and applicable law.

## Agent processing
Before sending data to a provider or tool, verify purpose, authorization, provider terms, region requirements, retention behavior, and whether redaction or local processing is possible.

## Memory and logs
Do not retain data merely because it appeared in a conversation. Memory and telemetry require a defined purpose and retention period. Secrets and unnecessary personal data MUST be excluded.

## Deletion
Define deletion propagation across primary stores, caches, vector indexes, logs, backups, and derived artifacts. Document limitations where immediate physical deletion is not possible.
