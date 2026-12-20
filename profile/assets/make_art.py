# Regenerates the profile artwork: python3 profile/assets/make_art.py profile/assets
# Social card PNG: rsvg-convert profile/assets/social-preview.svg -o profile/assets/social-preview.png
import sys, os
out = sys.argv[1]
NAVY, NAVY2, LINE, WHITE, SOFT, ORANGE = "#0E1B2C", "#16263B", "#2A3E59", "#F2F4F7", "#9FB0C6", "#F28C28"
SANS = "Helvetica, Arial, 'DejaVu Sans', sans-serif"
MONO = "ui-monospace, Menlo, Consolas, 'DejaVu Sans Mono', monospace"
REPOS = ["[SPEC-1]", "[gatepost]", "[proc_track]", "[threat-signal-console]", "[swp]"]

def nameplate(W=1200, H=260, big=92, ty=None):
    ty = ty or H*0.50
    grid = "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}" stroke="{NAVY2}" stroke-width="1"/>' for x in range(0, W, 40))
    grid += "".join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{NAVY2}" stroke-width="1"/>' for y in range(0, H, 40))
    repos = "   ".join(REPOS)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
  <title>[CLS-1000] GitHub account of ominous-22</title>
  <rect width="{W}" height="{H}" rx="10" fill="{NAVY}"/>
  <g opacity="0.55">{grid}</g>
  <rect x="48" y="{ty-big*0.78}" width="8" height="{big*0.82}" fill="{ORANGE}"/>
  <text x="76" y="{ty}" font-family="{SANS}" font-size="{big}" font-weight="700" letter-spacing="2" fill="{WHITE}">[CLS-1000]</text>
  <text x="80" y="{ty+big*0.52}" font-family="{MONO}" font-size="{big*0.21:.0f}" fill="{SOFT}">github account of <tspan fill="{ORANGE}">ominous-22</tspan> · tools, engines and research</text>
  <line x1="48" y1="{H-58}" x2="{W-48}" y2="{H-58}" stroke="{LINE}" stroke-width="1"/>
  <text x="48" y="{H-26}" font-family="{MONO}" font-size="{max(15,big*0.17):.0f}" fill="{WHITE}">{repos}</text>
  <circle cx="{W-62}" cy="{H-32}" r="6" fill="{ORANGE}"/>
</svg>'''

STAGES = [("01","COLLECT","Public records and","official feeds"),
          ("02","SEAL","Exact bytes kept,","SHA-256 hashed"),
          ("03","TRIAGE","Deterministic gates,","same result every run"),
          ("04","INVESTIGATE","Evidence registered,","uncertainty shown"),
          ("05","REVIEW","Human sign-off,","sources and reply checked"),
          ("06","RELEASE","Signed records only,","audit trail kept")]
def strip():
    W, H, bw, gap, x0, y0 = 1200, 210, 168, 26, 30, 40
    g = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
         '<title>[The Six Stages] collect, seal, triage, investigate, review, release</title>',
         f'<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{SOFT}"/></marker></defs>',
         f'<rect width="{W}" height="{H}" rx="10" fill="{NAVY}"/>',
         f'<text x="{x0}" y="26" font-family="{MONO}" font-size="12" fill="{SOFT}">automation prepares · a person decides</text>']
    for i,(n,name,l1,l2) in enumerate(STAGES):
        x = x0 + i*(bw+gap); human = name=="REVIEW"
        g.append(f'<rect x="{x}" y="{y0}" width="{bw}" height="140" rx="6" fill="{NAVY2}" stroke="{ORANGE if human else LINE}" stroke-width="{2.4 if human else 1}"/>')
        g.append(f'<text x="{x+16}" y="{y0+44}" font-family="{MONO}" font-size="30" font-weight="700" fill="{ORANGE if human else WHITE}">{n}</text>')
        g.append(f'<text x="{x+16}" y="{y0+80}" font-family="{SANS}" font-size="13.5" font-weight="700" letter-spacing="1.6" fill="{WHITE}">{name}</text>')
        g.append(f'<text x="{x+16}" y="{y0+104}" font-family="{SANS}" font-size="12.5" fill="{SOFT}">{l1}</text>')
        g.append(f'<text x="{x+16}" y="{y0+121}" font-family="{SANS}" font-size="12.5" fill="{SOFT}">{l2}</text>')
        if human:
            g.append(f'<text x="{x+bw/2}" y="{y0+162}" text-anchor="middle" font-family="{MONO}" font-size="11" fill="{ORANGE}">the only way through</text>')
        if i<5:
            g.append(f'<line x1="{x+bw+3}" y1="{y0+70}" x2="{x+bw+gap-3}" y2="{y0+70}" stroke="{SOFT}" stroke-width="1.6" marker-end="url(#a)"/>')
    g.append('</svg>'); return '\n'.join(g)

os.makedirs(out, exist_ok=True)
open(f"{out}/nameplate.svg","w").write(nameplate())
open(f"{out}/stages.svg","w").write(strip())
open(f"{out}/social-preview.svg","w").write(nameplate(W=1280, H=640, big=170, ty=330))
