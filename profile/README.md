<img src="assets/nameplate.svg" alt="[switchboard] CLS-1000 · ominous-22: tools, engines and research. [SPEC-1] [gatepost] [proc_track] [threat-signal-console] [swp]" width="100%">

I build tools that collect public records and open sources, check them, and turn them into briefs you can trace back to the source.

In September 2026 they caught an error in Oregon's public bill data. I reported it, and the Legislature fixed it the next day.

**See it first:** [Sample World State Brief](https://cls-1000.github.io/github/sample-brief.html)

Built by Matthew Lakamp in Portland, Oregon. Self-taught. I design the systems, write code, and direct AI coding tools, then review and test the work before it merges. One rule I built in: nothing scored by rules alone gets published as a story.

**Looking for:** AI and automation engineering work.

*Uses open-source intelligence (OSINT), meaning publicly available sources. The code is proprietary, all rights reserved.*

---

**These tools read public records, keep proof of what the records said, and help one editor turn them into news you can check for yourself.** The news is published as [Notitia Civica](https://cls-1000.github.io/notitia-civica-ux/). Software does the collecting and checking. A person signs every story before it goes out.

> [!NOTE]
> These projects are in the early stages of development. They work, but expect changes and rough edges.

### [Start Here]

| If you want to... | Go to |
| --- | --- |
| Read the published stories | [Notitia Civica](https://cls-1000.github.io/notitia-civica-ux/) |
| Look up what happened to an Oregon bill in the 2025 session | [Oregon Civic Tracker](https://cls-1000.github.io/notitia-civica-ux/oregon-civic-tracker/) |
| Click through the tools without installing anything | [SWITCHBOARD demo](https://cls-1000.github.io/github/) (mostly sample data, not live news) |
| See how a story gets made | [notitia-civica-newsroom](https://github.com/CLS-1000/notitia-civica-newsroom) |
| Report a mistake in a story | [Corrections](#corrections) |

### [How a Story Gets Published]

<img src="assets/stages.svg" alt="The six stages: 01 collect, 02 triage, 03 seal, 04 draft, 05 review (human sign-off, the only way through), 06 release" width="100%">

1. **Collect.** The tools read public sources: news feeds, legislatures, courts, campaign finance filings and cyber threat lists.
2. **Triage.** Each lead gets the same four checks. Is it a duplicate? Is the source trustworthy? Does anything back it up? Is it fresh, or unusual? A lead backed only by news coverage waits until someone finds the original record.
3. **Seal.** The newsroom saves an exact copy of the source and takes its SHA-256 hash, a kind of fingerprint. If the copy changes later, the fingerprint stops matching.
4. **Draft.** The story is written from the sealed sources. Claude, an AI model, may write the first draft. Fixed rules then check the quotes, sources, wording and private information, and any problem blocks the story.
5. **Review.** The editor confirms five things: the sources were read, the quotes match, the people in the story were treated fairly, the legal risks were reviewed, and the summary is in plain language. Then the editor signs.
6. **Release.** Only signed stories go to the public site.

### [How the Tools Fit Together]

<img src="system-diagram.svg" alt="System diagram: public sources feed spec-1, proc_track, gatepost and threat-signal-console, which feed the newsroom: triage, seal, draft, rule checks, human sign-off, then the public site" width="100%">

**The main system**

| Repository | What it does | Where it stands |
| --- | --- | --- |
| [`spec-1`](https://github.com/CLS-1000/spec-1) | Finds leads. It reads more than 60 news and official feeds and scores each item on credibility, volume, velocity (how recent it is) and novelty. | Beta. Collects and scores daily; deeper analysis is run by hand. |
| [`proc_track`](https://github.com/CLS-1000/proc_track) | Replays the history of Oregon bills and checks that each step was allowed under the legislature's own rules. | Working. Covers four regular sessions; one falls short of its own quality test, and its README says so. |
| [`gatepost`](https://github.com/CLS-1000/gatepost) | Keeps a signed record of decisions and findings that can't be changed without it showing. Anyone can check a record offline. | Working command-line tool. |
| [`threat-signal-console`](https://github.com/CLS-1000/threat-signal-console) | Sorts cyber threat reports into escalated, watched or dropped, and shows why. | Working on one computer. It has no login, so it isn't ready to be hosted. |
| [`notitia-civica-newsroom`](https://github.com/CLS-1000/notitia-civica-newsroom) | The newsroom itself: triage, sealed sources, drafting, checks and sign-off. | In use. Runs on the editor's own computer. |
| [`notitia-civica-ux`](https://github.com/CLS-1000/notitia-civica-ux) | The public site, where signed stories appear. | [Live](https://cls-1000.github.io/notitia-civica-ux/) |

**Everything else**

| Repository | What it is |
| --- | --- |
| [`github`](https://github.com/CLS-1000/github) | [SWITCHBOARD](https://cls-1000.github.io/github/), a clickable demo. It runs on sample data, except for a set of archived SPEC-1 briefs. |
| [`swp`](https://github.com/CLS-1000/swp) | Service Plan Writer: repair plans for people who work on their own vehicles. Separate from the news tools. |
| [`CLS-1000.github.io`](https://github.com/CLS-1000/CLS-1000.github.io) | The [project website](https://cls-1000.github.io/). |

<details>
<summary>Older, archived and unfinished repositories</summary>

| Repository | What it is |
| --- | --- |
| [`spec-1V0.7`](https://github.com/CLS-1000/spec-1V0.7) | An earlier SPEC-1. Archived and replaced by `spec-1`. |
| [`cls-portfolio`](https://github.com/CLS-1000/cls-portfolio) | Early [case studies](https://cls-1000.github.io/cls-portfolio/). |
| [`cls-pod-automation`](https://github.com/CLS-1000/cls-pod-automation) | Scripts for running a print-on-demand Etsy shop. |
| [`labeldrift`](https://github.com/CLS-1000/labeldrift) | An experiment, not documented yet. |
| [`docs`](https://github.com/CLS-1000/docs) | An unedited documentation template. |
| [`psyche-ops`](https://github.com/CLS-1000/psyche-ops) | Empty. |
| [`.github-private`](https://github.com/CLS-1000/.github-private) | An earlier draft of this page. |

</details>

### [What AI Does Here]

- **It can** add notes to a lead, give a second opinion on a record, and write a first draft.
- **It can't** approve, sign or publish a story.

Records and leads carry a label that shows how far they have been checked:

| Label | What it means | Can it be published? |
| --- | --- | --- |
| `rule_based` | It passed the automatic checks, and nothing more. | No. It's a lead. |
| `llm_rejected` | An AI model checked it and would not confirm it. | No. It's a lead. |
| `code_verified` | The claim matches the saved source word for word. | Only as "the source says this", not as proof that it happened. |
| `llm_verified` | The word-for-word check and an AI model both agree. | Yes, once the editor signs. |

On a finished story, `llm_verified` means something different: the story passed the newsroom's checks and the editor signed it. The label comes from the signature, not from an AI model.

### [Check It Yourself]

You don't have to take our word for it. This checks the signed evidence behind a report on Oregon's veto records. You need Git and Python 3, and nothing else:

```bash
git clone https://github.com/CLS-1000/notitia-civica-ux
cd notitia-civica-ux/evidence
python3 verify.py or_veto_pack_2026-10-01/chain \
  --pubkey c7dbbf86b2e014fad70190276f4e20969743d2fa2bc7c13e48c95fdd91a7d0ad \
  --anchor or_veto_pack_2026-10-01/anchor.json
```

It should print `OK: 56 records, 1 seals, head 55`. The key is published in [OPERATOR_KEY.md](https://github.com/CLS-1000/notitia-civica-ux/blob/main/evidence/OPERATOR_KEY.md).

### [What This Can't Tell You]

- A matching fingerprint proves the saved copy hasn't changed. It doesn't prove the source was right.
- Public records can be incomplete, late or disputed.
- A lead is a reason to look closer. It is not a finding.

### [Corrections]

Found a mistake in a story? [Open an issue](https://github.com/CLS-1000/notitia-civica-ux/issues) with a link to the story and the source that shows the error. Corrections and retractions are listed on the [corrections page](https://cls-1000.github.io/notitia-civica-ux/trust/corrections/), never made silently.

### [Contributing and Rights]

- **Bugs and wrong results:** open an issue on the repository where you found the problem. The [contributing guide](https://github.com/CLS-1000/.github/blob/main/CONTRIBUTING.md) explains what is accepted.
- **Security problems:** report them privately, as the [security policy](https://github.com/CLS-1000/.github/blob/main/SECURITY.md) explains. Please don't open a public issue.
- **Using the code:** © Matthew J. Lakamp. All rights reserved, unless a repository's license says otherwise. The code is public so you can read it and check the results. That doesn't make it open source.

---

*Last checked against the code and the live site: December 21, 2026.*
