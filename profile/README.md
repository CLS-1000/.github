<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/masthead-dark.svg">
  <img src="assets/masthead.svg" alt="[CLS-1000] Public-Interest Intelligence, With the Evidence Attached. Collect, seal, triage, investigate, review, publish." width="100%">
</picture>

CLS-1000 turns public records into traceable civic briefings. It collects primary sources, seals the exact bytes it received, runs deterministic verification gates, and requires a documented human sign-off before anything is published.

### [How the System Fits Together]

<img src="system-diagram.svg" alt="CLS-1000 system diagram: public sources to collectors to the editorial desk, human sign-off, then the public site" width="100%">

Solid arrows carry records. The dashed lines are advisory: the local model writes notes but never decides what passes. Nothing reaches the public site without the human sign-off.

### [Repository System Matrix]

This is the inventory of the organization's public repositories, with their status and pipeline roles. The editorial desk and some collectors live in private repositories and are not listed. "Owner / rights" is the rights holder stated in each repository's license or README; "not stated" means the repository names none. "Feeds pipeline" reflects documented code paths, not a live integration test. A published project page does not mean its application runs as a hosted service.

| Repository | Maturity | Owner / rights | Deployment state | Public-facing status | Feeds main pipeline? |
| --- | --- | --- | --- | --- | --- |
| [`spec-1`](https://github.com/CLS-1000/spec-1) | Beta, v0.8.0 | Matthew J. Lakamp; all rights reserved | Daily GitHub Actions triage cycle (rule-based only) writes to the `data` branch; analysis runs locally; no Pages | Public source; research engine, not a hosted service | Yes — collection and triage; the desk's intake reads the `data` branch |
| [`proc_track`](https://github.com/CLS-1000/proc_track) | Active research/validation tool | EVASTARARCANA LLC; maintained solo; all rights reserved | Local tool; no Pages | Public source and research results | Yes — emits exchange envelopes read by the editorial desk; spec-1's CI installs it |
| [`gatepost`](https://github.com/CLS-1000/gatepost) | Active gp-canon/1 decision-record engine and daily-brief CLI (0.1.0); Alert Audit is a prototype | Single operator; all rights reserved, license undecided | Local CLI; no Pages | Public source and offline verification tools | Yes — the desk imports its evidence packs (runtime not verified) |
| [`threat-signal-console`](https://github.com/CLS-1000/threat-signal-console) | Functional local prototype; deployment and access control are not built | Apache License 2.0 | Local only; no Pages workflow or site | Public source; not a hosted analyst service | Yes — the desk imports its audit log (runtime not verified) |
| [`notitia-civica-ux`](https://github.com/CLS-1000/notitia-civica-ux) | Active publication and civic tracker | Not stated | GitHub Pages; published only by the editorial desk | Live public reporting and Oregon tracker ([site](https://cls-1000.github.io/notitia-civica-ux/)) | No — publication destination |
| [`github`](https://github.com/CLS-1000/github) | Demo | Not stated; all rights reserved | GitHub Pages | Public SWITCHBOARD demo on sample data, plus archived real SPEC-1 briefs; not live reporting | No — demo only |
| [`CLS-1000.github.io`](https://github.com/CLS-1000/CLS-1000.github.io) | Active organization website | Not stated | GitHub Pages; daily rebuild | Public organization website | Downstream only — the daily rebuild reads published stories |
| [`swp`](https://github.com/CLS-1000/swp) | Active local-first service-plan tool | Not stated | GitHub Pages; generated plans and diagnostic tool are local | Public project page; not a hosted repair service | No — standalone product |
| [`cls-pod-automation`](https://github.com/CLS-1000/cls-pod-automation) | Automation suite; no commits since August 2026 | Not stated | No Pages | Public source; no hosted service identified | No — standalone Etsy/POD automation |
| [`labeldrift`](https://github.com/CLS-1000/labeldrift) | Experimental; README is empty; has a PyPI publish workflow | Not stated | No Pages | Public source and archive; no deployed service identified | No documented connection |
| [`cls-portfolio`](https://github.com/CLS-1000/cls-portfolio) | Portfolio/case-study site; no commits since March 2026 | Not stated | GitHub Pages | Public portfolio site | No — showcase only |
| [`docs`](https://github.com/CLS-1000/docs) | Unmodified Mintlify starter template | MIT (Mintlify template) | No Pages | Public documentation source; no published docs site | No |
| [`psyche-ops`](https://github.com/CLS-1000/psyche-ops) | Empty repository | Not stated | No Pages | No product surface | No |
| [`.github`](https://github.com/CLS-1000/.github) | Organization profile and shared defaults | Not stated | No Pages | Public organization profile | No — governance/information only |
| [`.github-private`](https://github.com/CLS-1000/.github-private) | Longer organization profile draft; repository is public | MIT (cache-22) | No Pages | No separate product surface | No |
| [`spec-1V0.7`](https://github.com/CLS-1000/spec-1V0.7) | Archived predecessor (its README's "Production-Ready" label is out of date) | Matt Lakamp; all rights reserved | Archived; Pages workflow present but no site served | Public legacy source | No — superseded |

**Live vs. sample:** only signed reports on the [Notitia Civica site](https://cls-1000.github.io/notitia-civica-ux/) are live reporting. Briefs in SWITCHBOARD and repository samples are historical or sample material.

### [How It Works]

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stages-dark.svg">
  <img src="assets/stages.svg" alt="The six stages: 01 collect, 02 seal, 03 triage, 04 investigate, 05 review (human sign-off, the only way out), 06 publish" width="100%">
</picture>

1. **Collect**: public records and official source feeds
2. **Seal**: preserve the exact source bytes and their SHA-256 hashes
3. **Triage**: apply reproducible, deterministic gates
4. **Investigate**: register evidence and surface uncertainty
5. **Review**: human approval, source checks, and right-of-reply review
6. **Publish**: export only signed, verified records and keep the audit trail

Automation prepares records. Nothing is published without a human sign-off and checks the system enforces.

### [Verification Tiers]

| Tier | Meaning | Can it publish? |
| --- | --- | --- |
| `rule_based` | Passed the code gates; not confirmed | No, it's a lead |
| `llm_rejected` | The model would not confirm it | No, it's a lead |
| `code_verified` | The whole claim matched the sealed source word for word | Only as what the source says, never as proof an event happened |
| `llm_verified` | Code check and model agree | Yes, after human sign-off |

### [Evidence and Responsible Use]

- Source bytes are hashed when collected; later checks recompute those hashes. A hash shows the bytes are unchanged, not that the source was right.
- Records keep their custody, source tier, verification tier, and uncertainty.
- Model output is advisory and cannot make publication decisions.
- Right-of-reply status, conflicts, corrections, and retractions are tracked.
- Public records can be incomplete or disputed.
- Public repositories do not carry credentials, private source material, or unpublished research.
- Corrections are factual corrections, clarifications, or methodology updates, never silent rewrites.

### [Corrections]

Every correction and retraction is listed on the [Notitia Civica corrections page](https://cls-1000.github.io/notitia-civica-ux/trust/corrections/). To report an error in published reporting, open an issue on [`notitia-civica-ux`](https://github.com/CLS-1000/notitia-civica-ux/issues) with the report link and the source that shows the error.

### [Contributing]

Open an issue for factual corrections, false-positive reports, and system defects; each repository offers a form for each. Report security problems privately, as the [security policy](https://github.com/CLS-1000/.github/blob/main/SECURITY.md) explains, never in a public issue. Do not post credentials or evidence files in issues or pull requests. See the [contributing guide](https://github.com/CLS-1000/.github/blob/main/CONTRIBUTING.md) and [code of conduct](https://github.com/CLS-1000/.github/blob/main/CODE_OF_CONDUCT.md).

Suggested topics: `osint` · `public-records` · `civic-tech` · `journalism` · `legislative-intelligence` · `human-in-the-loop` · `evidence-integrity` · `audit-trail` · `deterministic-verification` · `python` · `fastapi`

---

<sub>**[About the Seal]** The hash on the masthead's seal is the SHA-256 of one sentence: *Nothing is published without a human sign-off.* Check it yourself:</sub>

```sh
printf '%s' 'Nothing is published without a human sign-off.' | sha256sum
```

<sub>It should start with `99067deabb3b`. Change one character and the hash changes completely. That is the same check every sealed record gets.</sub>

*Last reviewed: 18 December 2026, against each repository's documentation, license, workflows and live site.*
