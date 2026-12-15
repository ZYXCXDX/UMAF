# Conformance and Compatibility

## Conformance levels

| Level | Name | Evidence required |
|---|---|---|
| L0 | Referenced | The relevant UMAF concept is identified |
| L1 | Documented | A mapping, operating procedure, and limitations are documented |
| L2 | Schema-validated | Configurations validate against the published schema and semantic checks |
| L3 | Adapter-mapped | A maintained adapter translates the contract for a named platform/version |
| L4 | Runtime-tested | Automated tests verify behavior on the named runtime/version |
| L5 | Operationally verified | Deployment controls, monitoring, security review, incident response, and operational acceptance are evidenced |

A system MUST report only the highest level supported by complete evidence at all lower levels. L5 is deployment-specific and cannot be inherited simply by adopting this repository.

## Conformance statement

A conformance record must identify:
- UMAF contract and schema version.
- Target runtime, provider, and exact versions.
- Supported and unsupported capabilities.
- Data classes and regions permitted.
- Permission and approval mapping.
- Test commands, expected outcomes, and observed evidence.
- Verification date, owner, and known gaps.

## Validation boundaries

JSON Schema validates structure and declared constraints. Semantic validation checks relationships and cross-file consistency. Runtime tests check execution behavior. Operational verification checks deployment controls. None of these alone proves legal or regulatory compliance.

## Change management

A normative or schema change requires compatibility analysis, a migration path, and adapter review. Breaking changes use a major version for the affected contract.
