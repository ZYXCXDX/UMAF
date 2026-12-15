# Multi-Agent Incident Response Runbook

## Scope

Use this runbook for suspected credential exposure, data leakage, unauthorized tool actions, prompt-injection exploitation, compromised MCP servers, unsafe code execution, provider misrouting, memory poisoning, or loss of audit evidence.

## Roles

The incident lead coordinates response. The service owner controls runtime availability. The security owner directs containment and evidence handling. The data owner assesses affected information. The approval authority decides whether to resume high-impact workflows.

## Response phases

### 1. Detect and triage

Create an incident ID. Record time, affected environment, workflow/task/agent/tool/provider IDs, symptoms, detection source, and initial severity. Preserve sanitized evidence.

### 2. Contain

- Suspend affected agent/tool/provider route or workflow.
- Stop new assignments and prevent retries from triggering additional side effects.
- Revoke or rotate suspected credentials.
- Isolate compromised MCP servers, packages, or execution environments.
- Preserve the last known valid workflow state.

### 3. Assess impact

Identify affected users/tenants, data classes, providers/regions, tasks, memory namespaces, logs, caches, artifacts, and downstream side effects. Distinguish confirmed exposure from suspected exposure.

### 4. Recover

Restore from a verified configuration/checkpoint. Reconcile external actions before replay. Revalidate permissions, schemas, secrets, provider routes, and monitoring. Do not resume while critical unknowns remain.

### 5. Communicate

Notify accountable owners and affected parties according to the organization's incident and legal requirements. Share factual scope and mitigation without exposing credentials or unnecessary personal data.

### 6. Learn and close

Record root cause, timeline, controls that failed, containment, impact, remediation owner, due dates, and regression tests. Update threat model, skills, tools, permissions, and operational procedures.

## Evidence handling

Keep immutable sanitized event/trace references where possible. Do not copy secret values or sensitive payloads into ordinary tickets or agent memory. Restrict incident records to authorized responders.

## Return-to-service gate

The service owner, security owner, and data owner must confirm containment, credential rotation, policy restoration, data impact assessment, successful regression tests, and monitoring readiness before the affected capability resumes.
