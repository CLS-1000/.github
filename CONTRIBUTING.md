# [Contributing to CLS-1000]

Thank you for helping. This guide applies to every CLS-1000 repository that does not publish its own `CONTRIBUTING.md`.

## [What Is Welcome]

Issues are the main way to contribute. Open one for:

- **Factual corrections** to published reporting (use the [Factual Correction] form)
- **False positives** where a tool flagged or scored a record wrongly (use the [False Positive] form)
- **Defects** where a tool, workflow or site does not behave as documented (use the [Bug Report] form)

## [Pull Requests]

Several CLS-1000 repositories are proprietary, all rights reserved, and do not accept outside pull requests. Check the repository's license and README first. Where a repository says nothing, open an issue before writing code, so the change can be agreed before anyone spends time on it.

Maintainer and agent work follows these defaults:

- Work on a `claude/*`, `agent/*` or topic branch, never directly on `main` or `develop`.
- Open the pull request into `develop`. Where a repository has no `develop` branch, target the default branch and say so in the pull request.
- Keep each pull request to one purpose, and fill in the pull request template.
- Tests and CI must pass before merge.

## [Corrections]

Every correction and retraction is listed on the [Notitia Civica corrections page](https://cls-1000.github.io/notitia-civica-ux/trust/corrections/). To report an error, open an issue on [`notitia-civica-ux`](https://github.com/CLS-1000/notitia-civica-ux/issues/new/choose) with the link to the report and the primary source that shows the error. Corrections are recorded openly as factual corrections, clarifications or methodology updates, never as silent rewrites.

## [Ground Rules]

- Do not post credentials, tokens, private source material or evidence files in issues or pull requests.
- Report security problems privately. See the [security policy](SECURITY.md).
- Keep to the [code of conduct](CODE_OF_CONDUCT.md).
- CLS-1000 is nonpartisan. Issues that argue for or against a party, candidate or ballot measure will be closed.
