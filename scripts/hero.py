#!/usr/bin/env python3
"""Render the profile hero (dark + light) as self-hosted animated SVG. Run: python3 scripts/hero.py"""
import random
from pathlib import Path

W, H = 1200, 440
DARK = dict(bg0="#0b1020", bg1="#111a30", line="#5b7cc4", node="#8fb4ff", hot="#c4b5fd", ink="#f1f5ff", mut="#a9b6d3", panel="#0d1427", edge="#2a3a62")
LIGHT = dict(bg0="#f6f8fd", bg1="#e9eefa", line="#7d97cf", node="#3557a8", hot="#6d4fc2", ink="#111a30", mut="#465474", panel="#ffffff", edge="#c5d0e8")
LAYERS = [4, 6, 6, 3]
STEPS = ["problem", "spec", "agents", "evals", "production"]
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"

def svg(c):
    rnd = random.Random(7)
    xs = [770, 890, 1010, 1130]
    cols = [[(x, 170 + (i - (n - 1) / 2) * 46) for i in range(n)] for x, n in zip(xs, LAYERS)]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="Papontee Jaideesakunee, AI Engineer and Forward Deployed Engineer">',
         f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{c["bg0"]}"/><stop offset="1" stop-color="{c["bg1"]}"/></linearGradient></defs>',
         '<style>.p{animation:p 3.6s linear infinite;stroke-dasharray:14 400}@keyframes p{from{stroke-dashoffset:14}to{stroke-dashoffset:-400}}'
         '.n{animation:n 3.6s ease-in-out infinite}@keyframes n{50%{opacity:.45}}.c{animation:c 1.1s steps(1) infinite}@keyframes c{50%{opacity:0}}'
         '@media(prefers-reduced-motion:reduce){.p{display:none}.n,.c{animation:none}}</style>',
         f'<rect width="{W}" height="{H}" rx="18" fill="url(#g)"/>']
    for a, b in zip(cols, cols[1:]):
        for x0, y0 in a:
            for x1, y1 in b:
                d = f'M{x0},{y0:.0f}L{x1},{y1:.0f}'
                o.append(f'<path d="{d}" stroke="{c["line"]}" stroke-opacity=".28"/>')
                if rnd.random() < .3:
                    o.append(f'<path class="p" d="{d}" stroke="{c["hot"]}" stroke-width="2.4" stroke-linecap="round" style="animation-delay:-{rnd.random()*3.6:.2f}s"/>')
    for col in cols:
        for x, y in col:
            o.append(f'<circle class="n" cx="{x}" cy="{y:.0f}" r="8" fill="{c["node"]}" style="animation-delay:-{rnd.random()*3.6:.2f}s"/>')
    t = lambda x, y, s, size, fill, w=400, f=SANS, extra="": o.append(f'<text x="{x}" y="{y}" font-family="{f}" font-size="{size}" font-weight="{w}" fill="{fill}"{extra}>{s}</text>')
    t(56, 84, "$ whoami", 20, c["hot"], 600, MONO)
    t(56, 146, "Papontee Jaideesakunee", 50, c["ink"], 700)
    t(56, 192, "AI Engineer · Forward Deployed Engineer", 27, c["node"], 600)
    t(56, 236, "AI agents, RAG and voice AI, from business problem to production", 20, c["mut"])
    t(56, 276, "$ ship --to production<tspan class=\"c\"> ▍</tspan>", 20, c["hot"], 600, MONO)
    bw, gap = 190, 34.5
    for i, s in enumerate(STEPS):
        x = 56 + i * (bw + gap)
        o.append(f'<rect x="{x}" y="342" width="{bw}" height="54" rx="10" fill="{c["panel"]}" stroke="{c["edge"]}" stroke-width="1.5"/>')
        t(x + bw / 2, 375, s, 19, c["ink"], 600, MONO, ' text-anchor="middle"')
        if i:
            o.append(f'<path d="M{x-gap+5},369H{x-7}m-7,-6l7,6l-7,6" fill="none" stroke="{c["node"]}" stroke-width="2"/>')
    return "\n".join(o + ["</svg>"])

if __name__ == "__main__":
    out = Path(__file__).parent.parent / "assets"
    for name, c in (("dark", DARK), ("light", LIGHT)):
        (out / f"hero-{name}.svg").write_text(svg(c))
