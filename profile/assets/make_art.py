# Regenerates the profile artwork in the SWITCHBOARD demo's brand (CLS-1000/github brand/brand.css):
# Oxanium for display text, IBM Plex Mono for the rest, drawn as outlines so GitHub shows the real fonts.
# Fonts (SIL Open Font License) come from npm:
#   npm pack @fontsource/oxanium @fontsource/ibm-plex-mono   (then untar each into FONTS_DIR)
# Run:  python3 profile/assets/make_art.py profile/assets FONTS_DIR
# Social card PNG:  rsvg-convert profile/assets/social-preview.svg -o profile/assets/social-preview.png
import sys, os, glob
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

out, fonts_dir = sys.argv[1], sys.argv[2]
def find(pat): return glob.glob(os.path.join(fonts_dir, "**", pat), recursive=True)[0]
FONTS = {
    "display": TTFont(find("oxanium-latin-700-normal.woff")),
    "mono":    TTFont(find("ibm-plex-mono-latin-400-normal.woff")),
    "mono-b":  TTFont(find("ibm-plex-mono-latin-600-normal.woff")),
}
# brand.css
NAVY, DEEP, RULE, MIST, FROST, WHITE, ACCENT = "#0E1A2B", "#08111D", "#24344A", "#8FA3B8", "#D7DEE6", "#FFFFFF", "#F26A1B"

def width(s, font, size, ls=0):
    f = FONTS[font]; cmap = f.getBestCmap(); hm = f["hmtx"]; upm = f["head"].unitsPerEm
    return sum(hm[cmap.get(ord(c), cmap[ord(" ")])][0] for c in s) * size / upm + ls * (len(s) - 1)

def text(x, y, s, font, size, fill, anchor="start", ls=0):
    f = FONTS[font]; cmap = f.getBestCmap(); gs = f.getGlyphSet(); hm = f["hmtx"]; k = size / f["head"].unitsPerEm
    if anchor == "middle": x -= width(s, font, size, ls) / 2
    elif anchor == "end": x -= width(s, font, size, ls)
    pen = SVGPathPen(gs, ntos=lambda v: ("%.1f" % v).rstrip("0").rstrip(".")); cx = x
    for c in s:
        g = cmap.get(ord(c), cmap[ord(" ")])
        gs[g].draw(TransformPen(pen, (k, 0, 0, -k, cx, y)))
        cx += hm[g][0] * k + ls
    return f'<path fill="{fill}" d="{pen.getCommands()}"/>'

REPOS = ["[SPEC-1]", "[gatepost]", "[proc_track]", "[threat-signal-console]", "[swp]"]

def nameplate(W=1200, H=260, big=96, ty=128, sub=19, rep=16):
    grid = "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}"/>' for x in range(40, W, 40))
    grid += "".join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}"/>' for y in range(40, H, 40))
    t_w = width("[CLS-1000]", "display", big, 2)
    a = "github account of "; b = "ominous-22"; c = " · tools, engines and research"
    x2 = 80 + width(a, "mono", sub); x3 = x2 + width(b, "mono", sub)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img">
  <title>[CLS-1000] GitHub account of ominous-22: tools, engines and research</title>
  <rect width="{W}" height="{H}" rx="10" fill="{NAVY}"/>
  <g stroke="{RULE}" stroke-width="1" opacity="0.45">{grid}</g>
  <rect x="48" y="{ty-big*0.74}" width="8" height="{big*0.78}" fill="{ACCENT}"/>
  {text(76, ty, "[CLS-1000]", "display", big, WHITE, ls=2)}
  {text(80, ty+big*0.52, a, "mono", sub, MIST)}{text(x2, ty+big*0.52, b, "mono", sub, ACCENT)}{text(x3, ty+big*0.52, c, "mono", sub, MIST)}
  <line x1="48" y1="{H-58}" x2="{W-48}" y2="{H-58}" stroke="{RULE}" stroke-width="1"/>
  {text(48, H-26, "   ".join(REPOS), "mono", rep, FROST)}
  <circle cx="{W-62}" cy="{H-32}" r="6" fill="{ACCENT}"/>
</svg>'''

STAGES = [("01","COLLECT","Public records and","official feeds"),
          ("02","SEAL","Exact bytes kept,","SHA-256 hashed"),
          ("03","TRIAGE","Deterministic gates,","same result every run"),
          ("04","INVESTIGATE","Evidence registered,","uncertainty shown"),
          ("05","REVIEW","Human sign-off,","sources, reply checked"),
          ("06","RELEASE","Signed records only,","audit trail kept")]
def strip():
    W, H, bw, gap, x0, y0 = 1200, 214, 168, 26, 30, 42
    g = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img">',
         '<title>[The Six Stages] collect, seal, triage, investigate, review, release</title>',
         f'<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{MIST}"/></marker></defs>',
         f'<rect width="{W}" height="{H}" rx="10" fill="{NAVY}"/>',
         text(x0, 27, "automation prepares · a person decides", "mono", 12, MIST)]
    for i,(n,name,l1,l2) in enumerate(STAGES):
        x = x0 + i*(bw+gap); human = name=="REVIEW"
        g.append(f'<rect x="{x}" y="{y0}" width="{bw}" height="140" rx="6" fill="{DEEP}" stroke="{ACCENT if human else RULE}" stroke-width="{2.4 if human else 1}"/>')
        g.append(text(x+16, y0+44, n, "display", 32, ACCENT if human else WHITE))
        g.append(text(x+16, y0+78, name, "display", 15, WHITE, ls=1.4))
        g.append(text(x+16, y0+103, l1, "mono", 11.5, FROST))
        g.append(text(x+16, y0+120, l2, "mono", 11.5, FROST))
        if human: g.append(text(x+bw/2, y0+164, "the only way through", "mono", 11, ACCENT, anchor="middle"))
        if i<5: g.append(f'<line x1="{x+bw+3}" y1="{y0+70}" x2="{x+bw+gap-3}" y2="{y0+70}" stroke="{MIST}" stroke-width="1.6" marker-end="url(#a)"/>')
    g.append('</svg>'); return '\n'.join(g)

os.makedirs(out, exist_ok=True)
open(f"{out}/nameplate.svg","w").write(nameplate())
open(f"{out}/stages.svg","w").write(strip())
open(f"{out}/social-preview.svg","w").write(nameplate(W=1280, H=640, big=168, ty=330, sub=24, rep=22))
