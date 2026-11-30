# [CLS-1000]

## [Public-Interest Intelligence, With the Evidence Attached]

CLS-1000 turns public records into traceable civic briefings. It collects primary sources, seals the exact bytes it received, runs deterministic verification gates, and requires a documented human sign-off before anything is published.

### [How the System Fits Together]

```mermaid
flowchart LR
    subgraph SRC["Public sources"]
        S1["Legislature and courts"]
        S2["Campaign finance and filings"]
        S3["News and open feeds"]
        S4["Threat intel feeds"]
    end

    subgraph ENG["Collectors (one repo each)"]
        E1["spec-1<br/>harvest + 4-gate triage"]
        E2["proc_track<br/>legislative process"]
        E3["gatepost<br/>signed evidence packs"]
        E4["threat-signal-console<br/>cyber triage"]
    end

    subgraph DESK["Editorial desk (internal)"]
        D1["Seal<br/>exact bytes + SHA-256"]
        D2["Triage gates<br/>dedupe · authority ·<br/>corroboration · freshness"]
        D3["Draft<br/>World State Brief ·<br/>Field Dossier · Case File"]
        D4["Publication gates<br/>citations · quotes ·<br/>sources · PII"]
        D5(["Human sign-off"])
    end

    subgraph PUB["Public"]
        P1["notitia-civica-ux<br/>reports + Oregon tracker"]
    end

    S1 --> E1
    S1 --> E2
    S2 --> E1
    S3 --> E1
    S4 --> E4
    E1 --> D1
    E2 --> D1
    E3 --> D1
    E4 --> D1
    D1 --> D2 --> D3 --> D4 --> D5
    D5 -->|signed only| P1
    M["Local model<br/>(advisory notes only)"] -.-> D2
    M -.-> D3

    classDef human fill:#EA580C,stroke:#EA580C,color:#fff
    classDef advisory stroke-dasharray:4 3
    class D5 human
    class M advisory
```

Solid arrows carry records. The dashed lines are advisory: the local model writes notes but never decides what passes. Nothing reaches the public site without the human sign-off.

### [Active Systems]

| Repository | Status | Focus |
| --- | --- | --- |
| [`spec-1`](https://github.com/CLS-1000/spec-1) | Active | Intelligence pipeline: harvest, four-gate triage (credibility, volume, velocity, novelty), local-model verification, hand-off to the desk |
| [`notitia-civica-ux`](https://github.com/CLS-1000/notitia-civica-ux) | Active | **Notitia Civica**: public reports and the Oregon civic tracker ([live site](https://cls-1000.github.io/notitia-civica-ux/)) |
| [`gatepost`](https://github.com/CLS-1000/gatepost) | Active | Signed evidence packs and offline chain verification |
| [`proc_track`](https://github.com/CLS-1000/proc_track) | Active | Oregon legislative process tracking: vetoes, overrides, laws without signature |
| [`threat-signal-console`](https://github.com/CLS-1000/threat-signal-console) | Active | Cyber threat signal triage with analyst verdicts and a hash-chained audit log |
| [`github`](https://github.com/CLS-1000/github) | Demo | **SWITCHBOARD**: interactive demonstration on sample data ([open](https://cls-1000.github.io/github/)), not evidence of live reporting |

The editorial desk (custody, gates, sign-off and publication controls) and some collectors are internal and not public.

**Live vs. sample:** only signed reports on the [Notitia Civica site](https://cls-1000.github.io/notitia-civica-ux/) are live reporting. Briefs in SWITCHBOARD and in repository samples are historical or sample material.

### [How It Works]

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

### [Repository Types]

- **Active**: running pipelines and the public site
- **Demo**: SWITCHBOARD and archive examples; not evidence of live reporting
- **Reference or legacy**: historical material not wired into the current desk
- **Internal**: private systems that need credentials or infrastructure

Each README states its status: active, demo, archived, or internal.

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

Open an issue for factual corrections, false-positive reports, and system defects. Report security problems privately through GitHub's private vulnerability reporting on the affected repository, never in a public issue. Do not post credentials or evidence files in issues or pull requests.

Suggested topics: `osint` · `public-records` · `civic-tech` · `journalism` · `legislative-intelligence` · `human-in-the-loop` · `evidence-integrity` · `audit-trail` · `deterministic-verification` · `python` · `fastapi`

---

*Last reviewed: 30 November 2026, against each repository's default branch.*
