# Security Policy

## Scope

This repository contains a schema, templates, a validation CLI, a method note, and
three pilot dossiers. It has no server component and stores no credentials.

## Reporting

Please report security issues through GitHub's private vulnerability reporting
("Security" tab -> "Report a vulnerability") rather than a public issue.

Include:

- affected file/version or commit;
- a minimal reproduction (command and input);
- impact assessment;
- whether any token, personal data, or unpublished third-party material is exposed.

## Secrets

- Do not commit access tokens, API keys, cookies, or private endpoints.
- The checker runs offline and does not read environment variables.
- If a secret is committed, revoke it first, then rewrite history; deleting the
  file in a later commit is not sufficient.

## Data handling

- Dossiers contain only public metadata (titles, DOIs, URLs, patent publication
  numbers, assignees, public legal status).
- Do not paste confidential drafts, unpublished manuscripts, or non-public
  licensing terms into a dossier.
- Patent legal status recorded as `未确认` must stay `未确认` until verified in an
  official register; do not "fix" it by editing text.

## Legal disclaimer

This repository does not provide legal advice and does not assess patentability,
infringement, or freedom to operate. Consult qualified counsel for legal
conclusions.
