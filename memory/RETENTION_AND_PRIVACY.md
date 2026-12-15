# Memory Privacy Controls

## Privacy principles

Collect the minimum necessary information, use it only for the declared purpose, restrict retrieval to authorized scopes, retain it only as long as justified, and provide a correction/deletion path.

## Sensitive information

Do not store passwords, API keys, authentication tokens, private keys, session cookies, security answers, or other credentials. Avoid retaining sensitive personal data unless explicitly necessary, authorized, proportionate, and protected by the organization's policy and applicable law.

## Access separation

Use tenant/project/user namespaces and enforce access before retrieval. Agents must not retrieve another user's memory or unrelated project records. Search systems and vector indexes must enforce the same access model as the primary store.

## Privacy review

Before enabling new memory capture, answer:
- What exact purpose requires retention?
- Which fields are necessary?
- Who is the data owner and who can access it?
- Which provider/store/region processes the data?
- How long is it kept and how is it deleted?
- Can the purpose be achieved with an artifact reference or redacted summary instead?

## Subject requests

Authenticate the requester, determine which memory scopes are controlled by the deployment, and process correction/export/deletion through the authorized workflow. Explain backup/retention limits accurately; never claim deletion is complete before all applicable stores are addressed.

## Audit

Audit the request and operation metadata, not the sensitive content. Keep privacy incident records separate from ordinary agent memory.
