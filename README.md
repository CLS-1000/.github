# [How the System and Notitia Civica Work]

> [!NOTE]
> New here? Start with the [organization profile](profile/README.md). It explains the project in plain words and lists every public repository. This page is the more technical version.
>
> This repository also holds the shared defaults for every CLS-1000 repository that does not set its own: the [security policy](SECURITY.md), [contributing guide](CONTRIBUTING.md), [code of conduct](CODE_OF_CONDUCT.md), [support guide](SUPPORT.md), issue forms and pull request template.

Software collects and checks. A person decides. No script, rule or AI model can publish a story: every story goes through the same steps and needs the editor's signature.

## [1. From Public Source to Published Story]

```mermaid
flowchart LR
    A["Public sources"] --> B["Collectors<br/>(spec-1, proc_track, gatepost,<br/>threat-signal-console)"]
    B --> C["Triage<br/>(4 fixed checks)"]
    C -->|Primary source| D["Seal<br/>(exact copy + SHA-256)"]
    C -->|News coverage only| E["Research queue<br/>(needs a primary source)"]
    E -->|Primary source found| D
    D --> F["Draft + rule checks"]
    F --> G["Editor signs<br/>(5 confirmations)"]
    G --> H["Public site<br/>(notitia-civica-ux)"]
```

### [Collect]

[`spec-1`](https://github.com/CLS-1000/spec-1) reads news and official feeds. The newsroom also has its own collectors for sources such as SEC EDGAR filings and CFTC trading reports. Every tool hands its records over as data, and the newsroom never runs another tool's code.

### [Triage]

Each lead goes through four checks, in this order:

1. **Duplicate:** have we already seen it?
2. **Authority:** how trustworthy is the source?
3. **Corroboration:** does anything back it up?
4. **Freshness and anomaly:** is it recent, or unusual?

A local AI model may add notes for the editor. It has no effect on whether a lead passes. Leads backed only by secondary sources go to a research queue until someone finds the original record.

### [Seal]

The newsroom saves the exact bytes of each source and records their SHA-256 hash, the address and the time. A later change to the file no longer matches the hash. This proves the copy is unchanged. It does not prove the source was right.

### [Draft and Check]

Claude may write a first draft, or the editor can. Fixed rules then check the quotes, citations, mix of sources, loaded language and private information. No AI model is involved in these checks, and any problem blocks the story.

### [Sign Off]

The editor confirms five things before signing:

- **Sources read:** every cited primary source was read.
- **Quotes verified:** every quote was checked against its source.
- **Fairness reviewed:** the people in the story were treated fairly and given context.
- **Legal reviewed:** private information and defamation risk were reviewed.
- **Plain language reviewed:** the summary is free of insider jargon.

The rule checks run again at the moment of signing.

## [2. Two Tools With Tamper-Evident Records]

### [threat-signal-console: Sorting Cyber Threat Reports]

[`threat-signal-console`](https://github.com/CLS-1000/threat-signal-console) reads the CISA Known Exploited Vulnerabilities list and STIX 2.1 feeds. It groups reports about the same subject and scores each group on four gates.

```mermaid
flowchart LR
    S["Reports on one subject<br/>(CISA KEV / STIX 2.1)"] --> G["Four gates<br/>volume · velocity ·<br/>credibility · novelty"]
    G --> R["Result<br/>escalated · watched · dropped"]
    R --> V["Analyst verdict<br/>threat · noise · wrong tier"]
    R --> L["Hash-chained log"]
    V --> L
```

| Gate | What it asks |
| --- | --- |
| Volume | Is there enough reporting to pay attention to? |
| Velocity | Is reporting speeding up right now? |
| Credibility | How far can the sources be trusted? |
| Novelty | Does this add anything new? |

Each log entry includes the hash of the entry before it, so editing, removing or reordering an entry breaks the chain. The tool's own `verify` command checks this.

### [gatepost: Signed Decisions]

[`gatepost`](https://github.com/CLS-1000/gatepost) is a separate tool with its own record format. It writes a decision to an append-only chain before the action goes ahead, and seals the chain with an Ed25519 signature. Anyone with the published key can check a chain offline with one Python file.

### [proc_track: Checking the Oregon Legislature's Records]

[`proc_track`](https://github.com/CLS-1000/proc_track) isn't a tamper-evident log, but it feeds the same newsroom. It replays each Oregon bill's history and checks every step against our map of how bills move through each chamber. When it can't explain a history, it stops and says why.

## [3. How Publishing Is Protected]

```mermaid
flowchart LR
    P["1. Preflight<br/>every story is signed"] --> E["2. Export<br/>signed stories only"]
    E --> B["3. Build<br/>and check internal links"]
    B --> C["4. Copy and push<br/>to notitia-civica-ux"]
```

- **One way out.** Stories reach the public site only through the newsroom's publish step. `spec-1` does not publish to it.
- **Any failure stops the run.** An unsigned story, or one edited after signing, stops publishing.
- **Plain files.** The public site is static and built with Astro. Readers never touch the newsroom's database.
- **Tested before release.** The [newsroom repository](https://github.com/CLS-1000/notitia-civica-newsroom) tests the site's build, links, color contrast, page size and accessibility on GitHub.

GitHub Pages serves the result at [cls-1000.github.io/notitia-civica-ux](https://cls-1000.github.io/notitia-civica-ux/).
