# Data Classification

## Suggested classes
- **Public:** approved for unrestricted disclosure.
- **Internal:** non-public operational or project information.
- **Confidential:** sensitive business or user information requiring restricted access.
- **Restricted:** highly sensitive information requiring explicit authorization and specialized controls.

## Handling
Classify inputs before routing to providers, tools, memory stores, or logs. Apply data minimization and approved processing locations. If classification is unknown, treat the data conservatively and ask for clarification when needed.

## Provider routing
Provider fallback MUST preserve the original data handling requirements. Do not send restricted information to a provider merely because it is available or cheaper.
