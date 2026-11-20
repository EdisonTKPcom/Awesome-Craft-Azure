#!/usr/bin/env python3
"""Night-workshop pixel banner for Awesome Craft Azure. Original scene, no brand marks."""
from pathlib import Path

P = 8
W = 100
H = 34  # 800x272
out = []


def r(x, y, w, h, c, cls=None, extra=""):
    a = f' class="{cls}"' if cls else ""
    out.append(
        f'<rect x="{x*P}" y="{y*P}" width="{w*P}" height="{h*P}" fill="{c}"{a}{extra}/>'
    )


F = {
    "A": ["010", "101", "111", "101", "101"],
    "C": ["011", "100", "100", "100", "011"],
    "E": ["111", "100", "110", "100", "111"],
    "F": ["111", "100", "110", "100", "100"],
    "R": ["110", "101", "110", "101", "101"],
    "T": ["111", "010", "010", "010", "010"],
    "U": ["101", "101", "101", "101", "011"],
    "Z": ["111", "001", "010", "100", "111"],
    " ": ["000", "000", "000", "000", "000"],
}

style = """
<style>
.tw{animation:tw 2.4s steps(2) infinite}
@keyframes tw{0%,100%{opacity:1}50%{opacity:.15}}
.blink{animation:tw 1s steps(1) infinite}
.glow{animation:glow 1.6s steps(3) infinite}
.glow2{animation:glow 1.8s steps(3) infinite .5s}
.glow3{animation:glow 2s steps(3) infinite 1s}
@keyframes glow{0%,100%{opacity:.35}50%{opacity:1}}
.led{animation:led 1.2s steps(2) infinite}
.led2{animation:led 1.6s steps(2) infinite .4s}
.led3{animation:led 2s steps(2) infinite .8s}
@keyframes led{0%,100%{opacity:1}50%{opacity:.2}}
.sweep{animation:sweep 2.8s steps(4) infinite}
@keyframes sweep{0%,100%{opacity:.25}50%{opacity:1}}
.flow{animation:flow 2.2s steps(2) infinite}
.flow2{animation:flow 2.6s steps(2) infinite .6s}
@keyframes flow{0%,100%{opacity:.4}50%{opacity:1}}
</style>
"""


def glyph(ch, x, y, col="#e4f0f4"):
    rows = F[ch]
    for dy, row in enumerate(rows):
        for dx, bit in enumerate(row):
            if bit == "1":
                r(x + dx, y + dy, 1, 1, col)


# Deep teal night workshop, not a product colourway
sky = ["#071216", "#0a181e", "#0e2028", "#122830", "#183038", "#1e3840", "#244048"]
for i, c in enumerate(sky):
    r(0, i * 4, W, 4, c)
r(0, 26, W, 8, "#071014")
r(0, 26, W, 1, "#2a4850")

title = "CRAFT AZURE"
tx, ty = 28, 2
for i, ch in enumerate(title):
    glyph(ch, tx + i * 4, ty, "#e4f0f4")

# Distant blocky cloud shelves (workshop props, not a logo)
for x, y, w in ((8, 9, 10), (22, 8, 8), (78, 9, 10), (66, 8, 7)):
    r(x, y, w, 2, "#1a333c")
    r(x + 2, y - 1, w - 4, 1, "#1a333c")

# Workbench
r(2, 26, 96, 2, "#2c4448")
r(2, 28, 96, 5, "#0c1618")
r(2, 28, 96, 1, "#4a6868")

# Left: a resource rack / landing-zone grid
r(6, 13, 26, 13, "#0e181c")
r(6, 13, 26, 1, "#7eb8c4")
for col_i, x in enumerate(range(8, 30, 5)):
    r(x, 16, 4, 8, "#152428")
    r(x + 1, 17, 2, 1, "#7eb8c4", "led" if col_i % 2 == 0 else "led2")
    r(x + 1, 19, 2, 1, "#c4a06a", "glow" if col_i % 2 else "glow2")
    r(x + 1, 21, 2, 1, "#6cbc90", "led3")

# Centre: a template / building-block bench
r(36, 13, 28, 13, "#0e181c")
r(36, 13, 28, 1, "#c4a06a")
r(38, 16, 8, 5, "#152428")
r(39, 17, 6, 1, "#7eb8c4", "led")
r(39, 19, 6, 1, "#c4a06a", "glow")
r(48, 16, 8, 5, "#152428")
r(49, 17, 6, 1, "#6cbc90", "led2")
r(49, 19, 6, 1, "#d48a8a", "glow2")
r(58, 16, 4, 5, "#152428")
r(59, 17, 2, 3, "#7eb8c4", "sweep")
r(38, 22, 24, 2, "#121c20")
r(39, 22, 10, 1, "#c4a06a", "sweep")
r(50, 23, 8, 1, "#7eb8c4", "flow")

# Right: a cluster / container grid
r(68, 13, 26, 13, "#0e181c")
r(68, 13, 26, 1, "#6cbc90")
for i, x in enumerate(range(70, 92, 4)):
    for j, y in enumerate(range(16, 24, 3)):
        col = "#1a2c30"
        cls = None
        if (i + j) % 3 == 0:
            col = "#7eb8c4"
            cls = "glow"
        elif (i + j) % 3 == 1:
            col = "#2a4044"
        r(x, y, 3, 2, col, cls)

# Ceiling ticks
for i, x in enumerate(range(4, 96, 6)):
    cls = ["led", "led2", "led3"][i % 3]
    col = ["#7eb8c4", "#c4a06a", "#6cbc90", "#d48a8a"][i % 4]
    r(x, 10, 1, 1, col, cls)

out.append(
    f'<text x="{8}" y="{H*P-8}" font-family="monospace" font-size="12" fill="#c4d8d8">'
    f"&gt; open tooling, the cloud itself is not"
    f'<tspan class="blink">_</tspan></text>'
)

svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*P} {H*P}" '
    f'width="{W*P}" height="{H*P}" shape-rendering="crispEdges">'
    + style
    + "".join(out)
    + "</svg>"
)
dest = Path(__file__).resolve().parent / "assets" / "craft-azure.svg"
dest.write_text(svg)
print(f"wrote {dest} ({dest.stat().st_size} bytes)")
