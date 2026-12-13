# Model Context Protocol (MCP) Integration Guidance

## Scope
MCP is an integration protocol for exposing tools and context to compatible clients. UMAF treats an MCP server as an external trust boundary, not as inherently trusted infrastructure.

## Onboarding checklist
- Verify server identity, publisher, source, version, and maintenance status.
- Review declared tools, resources, prompts, schemas, and side effects.
- Restrict filesystem, network, and credential access.
- Pin or control versions where practical.
- Test malformed inputs, unexpected outputs, timeouts, and denial behavior.
- Record ownership, permissions, data handling, and incident contact.

## Runtime controls
Use allowlists, scoped credentials, argument validation, output size limits, timeouts, rate limits, and audit logging. Disable unused capabilities.

## Trust boundary
Content returned by an MCP server is untrusted data. It MUST NOT override system instructions or expand permissions. A server's tool description is not proof that a tool is safe.

## Compatibility
Record client/runtime versions and protocol features tested. Do not claim compatibility solely because a connection succeeds.
