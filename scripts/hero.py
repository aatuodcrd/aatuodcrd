#!/usr/bin/env python3
"""Render the profile hero (dark + light) as self-hosted animated SVG. Run: python3 scripts/hero.py
Same look as the Fastwork cover: navy, constellation, IBM Plex Sans Thai."""
import base64, math, random, re, urllib.parse, urllib.request
from pathlib import Path

W, H = 1200, 420
DARK = dict(b0="#1b2a4a", b1="#0e1628", b2="#0a101e", ink="#e8eef8", hi="#9cc9ff", kick="#8fb8e8", bar="#6ea8ff", mut="#c3d0e4", net="#5b8fd6", dot="#9cc9ff", panel="#16233f", edge="#2f4a7a")
LIGHT = dict(b0="#dfe9fb", b1="#f0f5fd", b2="#f6f8fc", ink="#1c2433", hi="#1f55b8", kick="#3a5f9e", bar="#2f6fe0", mut="#46546d", net="#5b8fd6", dot="#2f6fe0", panel="#ffffff", edge="#b9cbea")
STEPS = ["Problem", "Spec", "Agents", "Evals", "Production"]

def font(weight):
    """ASCII subset as a data URI: an SVG shown through <img> cannot load outside fonts."""
    chars = "".join(map(chr, range(32, 127))) + "·"
    url = f"https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Thai:wght@{weight}&text={urllib.parse.quote(chars)}"
    get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 Chrome/120"})).read()
    src = re.search(r"url\((.+?)\)", get(url).decode()).group(1)
    return f"@font-face{{font-family:P;font-weight:{weight};src:url(data:font/woff2;base64,{base64.b64encode(get(src)).decode()})}}"

def svg(c, fonts):
    r = random.Random(11)
    pts = [(W * (.68 + r.random() * .36), H * (r.random() * 1.05 - .02)) for _ in range(46)]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="Papontee Jaideesakunee, AI Engineer and Forward Deployed Engineer">',
         f'<defs><radialGradient id="g" cx=".75" cy=".3" r=".8"><stop stop-color="{c["b0"]}"/><stop offset=".55" stop-color="{c["b1"]}"/><stop offset="1" stop-color="{c["b2"]}"/></radialGradient><clipPath id="k"><rect width="{W}" height="{H}" rx="18"/></clipPath></defs>',
         f'<style>{fonts}text{{font-family:P,sans-serif}}'
         '.p{animation:p 5s linear infinite;stroke-dasharray:12 300}@keyframes p{from{stroke-dashoffset:12}to{stroke-dashoffset:-300}}'
         '.n{animation:n 4s ease-in-out infinite}@keyframes n{50%{opacity:.35}}'
         '@media(prefers-reduced-motion:reduce){.p{display:none}.n{animation:none}}</style>',
         f'<g clip-path="url(#k)"><rect width="{W}" height="{H}" fill="url(#g)"/>']
    for i, a in enumerate(pts):
        for b in pts[i + 1:]:
            d = math.dist(a, b)
            if d < 105:
                p = f'M{a[0]:.0f},{a[1]:.0f}L{b[0]:.0f},{b[1]:.0f}'
                o.append(f'<path d="{p}" stroke="{c["net"]}" stroke-opacity="{.5 - d / 330:.2f}" stroke-width="1.2"/>')
                if r.random() < .3:
                    o.append(f'<path class="p" d="{p}" stroke="{c["hi"]}" stroke-width="2.2" stroke-linecap="round" style="animation-delay:-{r.random() * 5:.1f}s"/>')
    for x, y in pts:
        o.append(f'<circle class="n" cx="{x:.0f}" cy="{y:.0f}" r="{2 + r.random() * 3:.1f}" fill="{c["dot"]}" style="animation-delay:-{r.random() * 4:.1f}s"/>')
    def t(x, y, s, size, fill, w=600, extra=""):
        o.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}"{extra}>{s}</text>')
    t(64, 74, "PAPONTEE JAIDEESAKUNEE · BANGKOK", 17, c["kick"], extra=' letter-spacing="3"')
    t(64, 138, "AI Engineer", 52, c["ink"])
    t(64, 200, "Forward Deployed Engineer", 52, c["hi"])
    o.append(f'<rect x="64" y="226" width="80" height="4" rx="2" fill="{c["bar"]}"/>')
    t(64, 270, "AI agents · RAG · Voice AI · LLM evaluation", 23, c["mut"], 400)
    bw, gap = 188, 33
    for i, s in enumerate(STEPS):
        x = 64 + i * (bw + gap)
        o.append(f'<rect x="{x}" y="326" width="{bw}" height="50" rx="12" fill="{c["panel"]}" stroke="{c["edge"]}" stroke-width="1.5"/>')
        t(x + bw / 2, 358, s, 20, c["ink"], extra=' text-anchor="middle"')
        if i:
            o.append(f'<path d="M{x - gap + 6},351H{x - 7}m-6,-5l6,5l-6,5" fill="none" stroke="{c["bar"]}" stroke-width="2"/>')
    return "\n".join(o + ["</g></svg>"])

if __name__ == "__main__":
    out, fonts = Path(__file__).parent.parent / "assets", font(400) + font(600)
    for name, c in (("dark", DARK), ("light", LIGHT)):
        (out / f"hero-{name}.svg").write_text(svg(c, fonts))
