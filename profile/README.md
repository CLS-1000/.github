# SPEC-1 UI Demo

Self-contained demo of the improved SPEC-1 desks. **No server, no API key.**

Open any HTML file in a browser:

| File | Desk |
|------|------|
| `index.html` | Triage — funnel, runs, 12 mock intelligence records, detail drawer |
| `legislative.html` | Legislative — Oregon measures + interim committees, brief pane |
| `narrative.html` | Narrative — drafts, publication gate, release dialog |

## Features you can click

- **Triage**: filter by tier / classification / priority, open any row for gates + reasoning + raw JSON
- **Legislative**: kind toggles (All / Measures / Interim / Other states), expand rows for model reasoning
- **Narrative**: generate (simulated), switch drafts, open release confirmation

Navigation links between the three files work when they sit in the same folder. Keep `shared.css` and `polish.js` beside them: `polish.js` adds the UTC mission clock and the one-time count-up on the readouts.

## Design

Uses the `shared.css` design system (dark terminal, teal accent, IBM Plex, status badges), with a polish layer at the end of the file: deep-space console surfaces, a warm amber lamp accent, Oxanium readout numerals, spring-loaded controls and gauge bars that fill when a record opens. Motion is skipped for anyone who has reduced motion turned on.
