# Agent Lifecycle

## States

| State | Meaning | May receive new tasks? |
|---|---|---|
| draft | Definition exists but is incomplete | No |
| configured | Required identity, capability, and policy references are present | No |
| validated | Schema, permission, and required evaluation checks passed | No |
| available | Approved for assignment | Yes |
| running | Actively processing an assigned task | Only within concurrency limit |
| blocked | Waiting for input, dependency, permission, or human action | No |
| suspended | Temporarily unavailable by policy or operator action | No |
| retired | Permanently removed from assignment | No |

## Valid transitions

- draft → configured: owner completes required profile fields.
- configured → validated: schema, permission, and evaluation checks pass.
- validated → available: accountable owner approves activation.
- available → running: orchestrator assigns an eligible task.
- running → available: task completes and state is clean.
- running → blocked: a required dependency or approval is unavailable.
- blocked → running: blocking condition is resolved and task state is revalidated.
- available/running/blocked → suspended: operator or policy disables assignment; running tasks must be safely stopped or reconciled.
- suspended → validated: remediation/evaluation is completed before reactivation.
- available/suspended → retired: owner approves permanent retirement.

A runtime may implement extra internal states but must map them to these portable states.

## Admission checklist

Before an agent becomes available, confirm stable ID, owner, purpose, role, capabilities, input/output contract, permission profile, tool scope, data classification, memory scope, deadlines, retry/cancellation behavior, evaluation, and audit identity.

## Revalidation triggers

Revalidate an agent when its model/provider, tool access, permission profile, skill set, memory namespace, runtime, system prompt, output schema, or external dependency changes materially. Permission changes require authorization review, not only a prompt review.

## Suspension and retirement

Suspension stops new assignments and should safely cancel or checkpoint in-flight work. Retirement removes the agent from routing, revokes credentials and permissions, records replacement guidance, and preserves historical task/audit references. Never recycle a retired ID for a different agent.
