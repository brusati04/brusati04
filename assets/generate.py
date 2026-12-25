"""Draws the animated chart at the top of the profile README.

Run:  python assets/generate.py
Edit the constants below to change texts, projects or colours. No dependencies.
The price series is random and only decorative.
"""
import random
from pathlib import Path

NAME = "Lorenzo"
TAGLINE = "I teach models to read markets, money and people."
PAST = ("BSc AI, Pavia", "110/110 cum laude")
PRESENT = ("MSc Fintech, USI Lugano", "today")
NEXT = ("ML on financial data", "simulating what comes next")
PROJECTS = [
    "capitol-political-tweets-nlp",
    "bluesky-sinner-alcaraz-analysis",
    "hotel-reviews-rnn-classifier",
    "smoking-prediction-body-signals",
    "kivy-cannon-game",
]

THEMES = {
    "dark": dict(bg="#12161F", line="#2A3140", text="#F3EADB", soft="#A9A596",
                 up="#4FB79A", down="#E0705A", sim="#F0B957"),
    "light": dict(bg="#FBF2E7", line="#E2D3C0", text="#231C17", soft="#75695D",
                  up="#1C7F67", down="#C24E37", sim="#B4720F"),
}

W, H = 840, 440
CANDLES, STEP, X0 = 44, 12, 46
NOW_X = X0 + CANDLES * STEP + 4
END_X = 796
SERIF = "Georgia, 'Times New Roman', serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"


def candles(rng):
    """Open, high, low, close in pixels (smaller y = higher price)."""
    out, price = [], 322.0
    for i in range(CANDLES):
        target = 322 - 118 * (i / (CANDLES - 1)) ** 1.5
        close = price + 0.35 * (target - price) + rng.gauss(0, 7.5)
        close = min(338, max(180, close))
        top, bottom = min(price, close), max(price, close)
        out.append((price, top - rng.uniform(2, 9), bottom + rng.uniform(2, 9), close))
        price = close
    return out


def simulation(rng, start):
    n = 20
    dx = (END_X - NOW_X) / n
    y, pts = start, [(NOW_X, start)]
    drift = rng.gauss(0, 1.9)
    for i in range(1, n + 1):
        y += drift + rng.gauss(0, 5.0)
        if not 156 < y < 300:          # bounce back instead of leaving the chart
            drift, y = -drift, min(300, max(156, y)) - drift
        pts.append((NOW_X + i * dx, y))
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)


def render(theme):
    c, rng = THEMES[theme], random.Random(11)
    data = candles(rng)
    last = data[-1][3]
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
         f'aria-label="{NAME}. {TAGLINE} {PAST[0]}, {PAST[1]}. {PRESENT[0]}. Next: {NEXT[0]}.">']
    s.append(f"""<style>
.serif{{font-family:{SERIF};fill:{c['text']}}}
.mono{{font-family:{MONO};font-size:15px;fill:{c['text']};stroke:{c['bg']};stroke-width:7px;stroke-linejoin:round;paint-order:stroke}}
.soft{{fill:{c['soft']}}}
.c{{transform-box:fill-box;transform-origin:center;animation:grow .45s cubic-bezier(.2,.9,.3,1.2) both}}
.f{{animation:fade .7s ease-out both}}
.p{{fill:none;stroke:{c['sim']};stroke-width:1.6;stroke-linejoin:round;stroke-dasharray:1 1;animation:sim 12s linear infinite both}}
.dot{{transform-box:fill-box;transform-origin:center;animation:ping 2s ease-out infinite}}
.tape{{animation:tape 38s linear infinite}}
@keyframes grow{{from{{opacity:0;transform:scaleY(0)}}to{{opacity:1;transform:none}}}}
@keyframes fade{{from{{opacity:0}}to{{opacity:1}}}}
@keyframes sim{{0%{{stroke-dashoffset:1;opacity:.75}}13%{{stroke-dashoffset:0;opacity:.75}}28%{{stroke-dashoffset:0;opacity:.75}}33%{{stroke-dashoffset:0;opacity:0}}100%{{stroke-dashoffset:0;opacity:0}}}}
@keyframes ping{{from{{transform:scale(1);opacity:.6}}to{{transform:scale(3.4);opacity:0}}}}
@keyframes tape{{to{{transform:translateX(-50%)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.later{{display:none}}.p{{opacity:.75}}}}
</style>""")
    s.append(f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="14" fill="{c["bg"]}" stroke="{c["line"]}"/>')

    for y in (190, 240, 290, 340):
        s.append(f'<path d="M40 {y}H800" stroke="{c["line"]}" stroke-width="1"/>')

    s.append(f'<text class="serif" x="40" y="70" font-size="50">{NAME}</text>')
    s.append(f'<text class="serif f" x="40" y="104" font-size="21" font-style="italic" style="animation-delay:.3s">{TAGLINE}</text>')

    for i, (o, hi, lo, cl) in enumerate(data):
        x, col = X0 + i * STEP, c["up"] if cl <= o else c["down"]
        top, h = min(o, cl), max(2.5, abs(cl - o))
        s.append(f'<g class="c" style="animation-delay:{0.2 + i * 0.045:.2f}s"><path d="M{x} {hi:.1f}V{lo:.1f}" stroke="{col}" stroke-width="1.4"/>'
                 f'<rect x="{x-3.8}" y="{top:.1f}" width="7.6" height="{h:.1f}" rx="1" fill="{col}"/></g>')

    # Past, above the candles
    px = X0 + 25 * STEP
    s.append(f'<g class="f" style="animation-delay:1.5s"><path d="M{px} 200V{data[25][1]-8:.1f}" stroke="{c["soft"]}"/>'
             f'<text class="mono" x="{px}" y="172" text-anchor="middle">{PAST[0]}</text>'
             f'<text class="mono soft" x="{px}" y="192" text-anchor="middle">{PAST[1]}</text></g>')
    # Present, below the candles
    s.append(f'<g class="f" style="animation-delay:2.2s"><path d="M{NOW_X} {last+10:.1f}V318" stroke="{c["soft"]}" stroke-dasharray="3 4"/>'
             f'<text class="mono" x="{NOW_X}" y="338" text-anchor="middle">{PRESENT[0]}</text>'
             f'<text class="mono soft" x="{NOW_X}" y="358" text-anchor="middle">{PRESENT[1]}</text></g>')
    # Future
    for k in range(3):
        for j in range(8):
            cls = "p" if k == 0 else "p later"
            s.append(f'<path class="{cls}" pathLength="1" d="{simulation(rng, last)}" style="animation-delay:{2.4 + 4 * k + j * 0.07:.2f}s"/>')
    s.append(f'<g class="f" style="animation-delay:2.4s"><circle class="dot" cx="{NOW_X}" cy="{last:.1f}" r="4.5" fill="{c["sim"]}"/>'
             f'<circle cx="{NOW_X}" cy="{last:.1f}" r="4.5" fill="{c["sim"]}"/>'
             f'<text class="mono" x="800" y="118" text-anchor="end">{NEXT[0]}</text>'
             f'<text class="mono soft" x="800" y="138" text-anchor="end">{NEXT[1]}</text></g>')

    # Tape with project names
    gap = 44
    items, x = [], 0
    for _ in range(2):
        for name in PROJECTS:
            w = len(name) * 9
            items.append(f'<text class="mono soft" x="{x}" y="413" textLength="{w}" style="stroke:none">{name}</text>'
                         f'<circle cx="{x + w + gap/2}" cy="408" r="2.2" fill="{c["sim"]}"/>')
            x += w + gap
    s.append(f'<defs><clipPath id="t"><rect x="1" y="386" width="{W-2}" height="{H-388}"/></clipPath></defs>'
             f'<path d="M1 385H{W-1}" stroke="{c["line"]}"/>'
             f'<g clip-path="url(#t)"><g transform="translate(40 0)"><g class="tape">{"".join(items)}</g></g></g></svg>')
    svg = "\n".join(s)
    return svg.replace("translateX(-50%)", f"translateX(-{x/2}px)")


if __name__ == "__main__":
    here = Path(__file__).parent
    for theme in THEMES:
        (here / f"chart-{theme}.svg").write_text(render(theme), encoding="utf-8")
        print("written", f"chart-{theme}.svg")
