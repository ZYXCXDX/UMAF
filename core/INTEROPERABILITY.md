# Interoperability Model

## Goal
UMAF aims to make concepts transferable across agent runtimes without assuming that configuration files, tools, memory systems, or model behaviors are identical.

## Interoperability surfaces
- **Instruction surface:** repository and agent-specific guidance.
- **Skill surface:** reusable procedures and resources.
- **Tool surface:** callable operations and schemas.
- **Context surface:** inputs, retrieval, and memory.
- **Orchestration surface:** tasks, state transitions, handoffs, and approvals.
- **Evaluation surface:** datasets, rubrics, metrics, and evidence.

## Translation rules
1. Preserve the meaning and security intent of a contract.
2. Map unsupported concepts explicitly.
3. Never silently remove permissions, approval gates, data constraints, or validation requirements.
4. Keep provider-specific syntax in adapters.
5. Record the target platform/version and verification evidence.

## Portability boundaries
Textual similarity is not behavioral equivalence. Different runtimes may interpret instruction precedence, tool calls, structured outputs, streaming, and context differently. Runtime tests are required for behavioral claims.
