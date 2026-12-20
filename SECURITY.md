# [Security Policy]

This policy applies to every CLS-1000 repository that does not publish its own `SECURITY.md`.

## [Reporting a Vulnerability]

Report security problems privately. Do not open a public issue, pull request or discussion about them.

1. Go to the affected repository's **Security** tab and choose **Report a vulnerability**. This opens a private advisory that only the maintainers can see.
2. Include the repository, the affected file or feature, the steps to reproduce, and the impact you expect.
3. If the repository does not show **Report a vulnerability**, open a public issue titled `[Security Contact Request]` that names only the repository. Do not include any details; a maintainer will reply with a private channel.

## [What Counts]

- Leaked credentials, tokens or private source material in a public repository
- A way to publish, alter or delete records without the human sign-off
- A way to break or silently rewrite an evidence hash or hash-chained audit log
- Code execution, injection or path traversal in a CLS-1000 tool
- Exposure of unpublished research or editor-only metadata on a public site

Disputes about the accuracy of published reporting are corrections, not security issues. See the [corrections process](CONTRIBUTING.md#corrections).

## [What to Expect]

CLS-1000 is maintained by a single operator. Reports are acknowledged as soon as practical, usually within a week, and fixes are prioritized by impact. Please give a reasonable window to fix the problem before you disclose it publicly.

## [Supported Versions]

Only the current default or integration branch of each active repository receives security fixes. Archived repositories, such as `spec-1V0.7`, do not.
