# Runtime and Platform Adapters

Adapters translate UMAF concepts into the conventions of a specific agent runtime, coding assistant, orchestration framework, or tool client.

## Adapter responsibilities
- Declare supported runtime and version.
- Map universal agent metadata to native configuration.
- Map skill discovery and loading behavior.
- Translate tool and handoff contracts.
- Declare unsupported concepts and lossy mappings.
- Include validation steps and compatibility tests.

## Compatibility record
Each adapter SHOULD document: target platform, tested version, supported features, limitations, required files, setup steps, and last verification date.

## Safety
An adapter MUST NOT silently broaden permissions or weaken governance requirements.
