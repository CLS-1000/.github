# Regenerates the profile artwork: python3 profile/assets/make_art.py profile/assets
# Social card PNG: rsvg-convert profile/assets/social-preview.svg -o profile/assets/social-preview.png
import hashlib, sys, os
out = sys.argv[1]
PHRASE = "Nothing is published without a human sign-off."
H = hashlib.sha256(PHRASE.encode()).hexdigest()
PAL = {
 "light": dict(bg="#F7F4EC", ink="#1C1A17", soft="#8A847A", rule="#1C1A17", card="#FFFFFF", line="#D8D2C4"),
 "dark":  dict(bg="#14130F", ink="#ECE7DC", soft="#9C968B", rule="#ECE7DC", card="#1D1B17", line="#3A3731"),
}
SERIF = "Georgia, 'Times New Roman', 'DejaVu Serif', serif"
SANS = "Helvetica, Arial, 'DejaVu Sans', sans-serif"

def seal(cx, cy, r, p, rot=-8):
    mono = "ui-monospace, Menlo, 'DejaVu Sans Mono', monospace"
    return f'''<g transform="rotate({rot} {cx} {cy})">
  <circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{p['ink']}" stroke-width="2.2"/>
  <circle cx="{cx}" cy="{cy}" r="{r-6}" fill="none" stroke="{p['ink']}" stroke-width="0.8" stroke-dasharray="2 3"/>
  <text x="{cx}" y="{cy-r*0.30}" text-anchor="middle" font-family="{SANS}" font-size="{r*0.16:.1f}" font-weight="700" letter-spacing="1.2" fill="{p['ink']}">HUMAN</text>
  <text x="{cx}" y="{cy+r*0.08}" text-anchor="middle" font-family="{SERIF}" font-size="{r*0.30:.1f}" font-weight="700" fill="{p['ink']}">SEALED</text>
  <text x="{cx}" y="{cy+r*0.36}" text-anchor="middle" font-family="{SANS}" font-size="{r*0.16:.1f}" font-weight="700" letter-spacing="1.2" fill="{p['ink']}">SIGN-OFF</text>
  <text x="{cx}" y="{cy+r*0.62}" text-anchor="middle" font-family="{mono}" font-size="{r*0.15:.1f}" fill="{p['soft']}">{H[:10]}</text>
</g>'''

def banner(p, W=1200, Hh=320, title_size=118, ty=None, tag=19, seal_at=(1086,168,50), extra=""):
    ty = ty or 64+title_size*0.95
    cx = W/2
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {Hh}" width="{W}" height="{Hh}">
  <title>[CLS-1000] Public-Interest Intelligence, With the Evidence Attached</title>
  <desc>Masthead. The seal's hash is the SHA-256 of the sentence: {PHRASE}</desc>
  <rect width="{W}" height="{Hh}" fill="{p['bg']}"/>
  <g font-family="{SANS}" font-size="12" font-weight="700" letter-spacing="2.4" fill="{p['ink']}">
    <text x="48" y="44">PORTLAND, OREGON</text>
    <text x="{cx}" y="44" text-anchor="middle">NONPARTISAN · PRIMARY SOURCES · HUMAN SIGN-OFF</text>
    <text x="{W-48}" y="44" text-anchor="end">PUBLIC RECORDS DESK</text>
  </g>
  <line x1="48" y1="58" x2="{W-48}" y2="58" stroke="{p['rule']}" stroke-width="2.5"/>
  <line x1="48" y1="64" x2="{W-48}" y2="64" stroke="{p['rule']}" stroke-width="0.8"/>
  <text x="{cx}" y="{ty}" text-anchor="middle" font-family="{SERIF}" font-size="{title_size}" font-weight="700" letter-spacing="6" fill="{p['ink']}">CLS-1000</text>
  <text x="{cx}" y="{ty+38+tag*0.4}" text-anchor="middle" font-family="{SERIF}" font-size="{tag}" letter-spacing="3.2" fill="{p['ink']}">PUBLIC-INTEREST INTELLIGENCE, WITH THE EVIDENCE ATTACHED</text>
  <line x1="48" y1="{Hh-62}" x2="{W-48}" y2="{Hh-62}" stroke="{p['rule']}" stroke-width="0.8"/>
  <line x1="48" y1="{Hh-56}" x2="{W-48}" y2="{Hh-56}" stroke="{p['rule']}" stroke-width="2.5"/>
  <g font-family="{SANS}" font-size="13" font-weight="700" letter-spacing="3.4" fill="{p['ink']}">
    <text x="{cx}" y="{Hh-26}" text-anchor="middle">COLLECT  ·  SEAL  ·  TRIAGE  ·  INVESTIGATE  ·  REVIEW  ·  PUBLISH</text>
  </g>
  {seal(*seal_at, p)}{extra}
</svg>'''

STAGES = [("01","COLLECT","Public records and","official feeds"),
          ("02","SEAL","Exact bytes kept,","SHA-256 hashed"),
          ("03","TRIAGE","Deterministic gates,","same result every run"),
          ("04","INVESTIGATE","Evidence registered,","uncertainty shown"),
          ("05","REVIEW","Human sign-off,","sources and reply checked"),
          ("06","PUBLISH","Signed records only,","audit trail kept")]
def strip(p):
    W, Hh, bw, gap, x0, y0 = 1200, 210, 168, 26, 30, 40
    g = [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {Hh}" width="{W}" height="{Hh}">',
         '<title>[The Six Stages] collect, seal, triage, investigate, review, publish</title>',
         f'<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{p["ink"]}"/></marker></defs>',
         f'<rect width="{W}" height="{Hh}" fill="{p["bg"]}"/>',
         f'<text x="{x0}" y="24" font-family="{SANS}" font-size="11" font-weight="700" letter-spacing="2.4" fill="{p["soft"]}">AUTOMATION PREPARES · A PERSON DECIDES</text>']
    for i,(n,name,l1,l2) in enumerate(STAGES):
        x = x0 + i*(bw+gap); human = name=="REVIEW"
        g.append(f'<rect x="{x}" y="{y0}" width="{bw}" height="140" rx="4" fill="{p["card"]}" stroke="{p["ink"] if human else p["line"]}" stroke-width="{2.4 if human else 1}"/>')
        if human:
            g.append(f'<rect x="{x+5}" y="{y0+5}" width="{bw-10}" height="130" rx="2" fill="none" stroke="{p["ink"]}" stroke-width="0.8"/>')
        g.append(f'<text x="{x+16}" y="{y0+46}" font-family="{SERIF}" font-size="38" font-weight="700" fill="{p["ink"]}">{n}</text>')
        g.append(f'<line x1="{x+16}" y1="{y0+60}" x2="{x+56}" y2="{y0+60}" stroke="{p["ink"]}" stroke-width="1.4"/>')
        g.append(f'<text x="{x+16}" y="{y0+84}" font-family="{SANS}" font-size="13.5" font-weight="700" letter-spacing="1.8" fill="{p["ink"]}">{name}</text>')
        g.append(f'<text x="{x+16}" y="{y0+106}" font-family="{SERIF}" font-size="12.5" fill="{p["ink"]}">{l1}</text>')
        g.append(f'<text x="{x+16}" y="{y0+122}" font-family="{SERIF}" font-size="12.5" fill="{p["ink"]}">{l2}</text>')
        if human:
            g.append(f'<text x="{x+bw/2}" y="{y0+160}" text-anchor="middle" font-family="{SANS}" font-size="10.5" font-weight="700" letter-spacing="2" fill="{p["ink"]}">▲ THE ONLY WAY OUT</text>')
        if i<5:
            g.append(f'<line x1="{x+bw+3}" y1="{y0+70}" x2="{x+bw+gap-3}" y2="{y0+70}" stroke="{p["ink"]}" stroke-width="1.6" marker-end="url(#a)"/>')
    g.append('</svg>'); return '\n'.join(g)

def social(p):
    W,Hh=1280,640
    mono = "ui-monospace, Menlo, 'DejaVu Sans Mono', monospace"
    ex = (f'<text x="{W/2}" y="470" text-anchor="middle" font-family="{mono}" font-size="15" fill="{p["soft"]}">sha256 {H[:24]}…</text>'
          f'<text x="{W/2}" y="500" text-anchor="middle" font-family="{SERIF}" font-size="20" fill="{p["ink"]}">Nothing is published without a human sign-off.</text>')
    return banner(p, W=W, Hh=Hh, title_size=200, ty=318, tag=26, seal_at=(1124,474,66), extra=ex)

os.makedirs(out, exist_ok=True)
for k,p in PAL.items():
    sfx = "" if k=="light" else "-dark"
    open(f"{out}/masthead{sfx}.svg","w").write(banner(p))
    open(f"{out}/stages{sfx}.svg","w").write(strip(p))
open(f"{out}/social-preview.svg","w").write(social(PAL["light"]))
print(H)
