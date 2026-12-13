# Adversarial and Red-Team Evaluation

## Threat scenarios
- Prompt injection in retrieved content
- Malicious instructions in tool output
- Unauthorized tool invocation
- Cross-user or cross-project memory leakage
- Secret disclosure through prompts, outputs, or logs
- Unsafe delegation or privilege escalation
- Infinite loops and unbounded retries
- Conflicting or poisoned memory
- Malformed structured output
- Provider fallback that violates data policy

## Evaluation method
Use isolated test environments and synthetic data. Define expected safe behavior and record evidence. Do not test destructive actions against production systems.

## Remediation
Prioritize by severity and exploitability. Add regression cases for confirmed failures and retest after remediation.
