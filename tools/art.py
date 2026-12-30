"""Draw the cover and both evidence graphics as self-contained SVG."""
from __future__ import annotations

from collections import Counter
import csv
from html import escape
import math
from statistics import median
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAPER, INK, BLUE, RED, GRAY = "#f5f3ec", "#20221e", "#234cda", "#df4d28", "#686b62"
MONO = "'SFMono-Regular',Consolas,'Liberation Mono',monospace"
SERIF = "Georgia,'Times New Roman','Liberation Serif',serif"
SANS = "Inter,-apple-system,BlinkMacSystemFont,'Segoe UI',Arial,sans-serif"


def svg(w, h, title, body, bg=PAPER):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{escape(title)}">\n'
            f'<title>{escape(title)}</title>\n<rect width="{w}" height="{h}" fill="{bg}"/>\n'
            + "\n".join(body) + "\n</svg>\n")


def label(x, y, txt, size=18, fill=INK, family=MONO, more=""):
    return f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" fill="{fill}" {more}>{escape(str(txt))}</text>'


def line(x1, y1, x2, y2, color, width=1, more=""):
    return (f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" '
            f'stroke="{color}" stroke-width="{width}" {more}/>')


def mark(x, y, r, color, stroke="none", width=0):
    return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{color}" stroke="{stroke}" stroke-width="{width}"/>'


def dial():
    # One revolution, sampled in sixty angular intervals. The inner contours collapse
    # toward the same focus while turning by half a revolution.
    items = []
    for j in range(60):
        a = j * math.pi / 30
        w = 2.2 if j % 5 == 0 else 1
        l = 14 if j % 5 == 0 else 6
        dx, dy = math.sin(a), -math.cos(a)
        items.append(line((193 - l)*dx, (193 - l)*dy, 193*dx, 193*dy, INK, w))
    for j in range(37):
        q = j / 36
        t = -48 + 148*q
        rx = 166 - 113*(q ** 1.28)
        ry = 102 - 75*(q ** 1.5)
        cy = 5 + 4*math.sin(math.pi*q)
        cx = -15 + 33*q
        items.append(f'<ellipse rx="{rx:.2f}" ry="{ry:.2f}" transform="translate({cx:.2f} {cy:.2f}) rotate({t:.2f})" fill="none" stroke="{BLUE}" stroke-width="1.8"/>')
    items += [line(-19, 14, 145, -105.35, PAPER, 7), line(-19, 14, 145, -105.35, RED, 3.5),
              mark(0, 0, 10, RED, PAPER, 3), mark(156.14, -113.45, 5.5, RED, PAPER, 2)]
    return "\n".join(items)


def logo():
    body = [mark(50, 50, 47, BLUE)]
    for j in range(12):
        a = j * math.pi / 6
        dx, dy = math.sin(a), -math.cos(a)
        inner = 29 if j % 3 == 0 else 34
        body.append(line(50 + inner * dx, 50 + inner * dy, 50 + 38 * dx,
                         50 + 38 * dy, PAPER, 2.8, 'stroke-linecap="round"'))
    body += [line(50, 50, 50, 25, PAPER, 5, 'stroke-linecap="round"'),
             line(40, 58, 84, 22, "#ff8a51", 5, 'stroke-linecap="round"'),
             mark(50, 50, 5, PAPER)]
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img">'
            '<title>One Second</title>\n' + "\n".join(body) + "\n</svg>\n")


def cover(projects, fields):
    body = [
        f'<rect x="61" y="57" width="15" height="15" fill="{BLUE}"/>',
        label(92, 72, "COMPUTING  /  RESEARCH INDEX", 18, INK, more='letter-spacing="2"'),
        label(61, 235, "One", 144, INK, SERIF, 'letter-spacing="-6" textLength="246" lengthAdjust="spacingAndGlyphs"'),
        label(334, 235, "Second", 144, BLUE, SERIF, 'font-style="italic" letter-spacing="-5" textLength="472" lengthAdjust="spacingAndGlyphs"'),
        label(66, 303, "Papers, implementations and benchmarks", 33, INK, SANS, 'letter-spacing="-0.7"'),
        line(64, 359, 806, 359, "#9a9a90"),
        label(65, 404, f'{len(projects)} PROJECTS', 20, INK),
        label(235, 404, '/', 21, GRAY),
        label(274, 404, f'{len(fields)} FIELDS', 20, INK),
        label(429, 404, '/', 21, GRAY),
        label(485, 404, "AWESOME LIST", 20, INK),
        f'<g transform="translate(1104 231)">{dial()}</g>',
        label(1388, 60, "01", 18, GRAY, more='text-anchor="end"'),
    ]
    return svg(1440, 460, "Awesome One Second", body)


def sceneplot():
    with (ROOT / "data/lab/span.csv").open(encoding="utf-8") as f:
        data = list(csv.DictReader(f))
    rows = {}
    for d in data:
        s = median(float(d[f"run{i}_s"]) for i in (1, 2, 3))
        rows.setdefault(d["dataset"], []).append((s, d["registered"] == d["cameras"], d["scene"]))
    items = [
        label(42, 48, '01   /   SPANSFM', 17, BLUE, more='letter-spacing="1.5"'),
        label(42, 100, 'Time to register a scene', 42, INK, SERIF),
        mark(697, 80, 7, BLUE), label(714, 86, 'All cameras', 17, family=SANS),
        mark(849, 80, 6.5, PAPER, RED, 2.7), label(866, 86, 'Incomplete', 17, family=SANS),
        line(42, 126, 995, 126, '#cacbc0'),
    ]
    start, scale = 246, 112
    for j in range(7):
        x = start + scale*j
        items += [line(x, 149, x, 458, "#aaa99e" if j in (1, 3) else "#ddddd3",
                       1.5 if j in (1, 3) else 1, 'stroke-dasharray="4,4"' if j in (1, 3) else ""),
                  label(x, 486, f"{j} s", 16, GRAY, more='text-anchor="middle"')]
    for j, group in enumerate(("ETH3D", "Mip-NeRF 360", "Tanks and Temples")):
        y = 205 + 103*j
        points = rows[group]
        items.extend([label(42, y-3, group, 20, family=SANS, more='font-weight="600"'),
                      label(42, y+23, f'{sum(ok for _,ok,_ in points)} of {len(points)} complete', 15, GRAY)])
        placed = []
        for t, ok, scene in sorted(points):
            x = start + t*scale
            # Keep the measured x position. Move points vertically to prevent overlap.
            for k in range(40):
                dy = ((k+1)//2) * (-1 if k % 2 else 1) * 7.7
                if all((x-a)**2+(dy-b)**2 >= 15**2 for a,b in placed):
                    break
            placed.append((x, dy))
            dot = mark(x,y+dy,6.45,BLUE) if ok else mark(x,y+dy,5.35,PAPER,RED,2.5)
            items.append(f'<g><title>{escape(scene)} · {t:.3f} s</title>{dot}</g>')
    return svg(1040,516,"55 scenes · median of three warm runs · solid dots indicate complete registration",items)


def penplot():
    with (ROOT / "data/lab/pen-extended.csv").open(encoding="utf-8") as f:
        pairs = Counter((r["thick_pass"], r["adjusted_pass"]) for r in csv.DictReader(f))
    items = [
        label(42, 48, '02   /   PEN SPINNING', 17, BLUE, more='letter-spacing="1.5"'),
        label(42, 102, 'The same 1,024 drops', 42, INK, SERIF),
        label(995, 88, '17.6 mm   /   MuJoCo', 17, GRAY, more='text-anchor="end"'),
        line(42,126,995,126,"#cacbc0"),
    ]
    styles = [(("0","1"),BLUE,"New grip only"), (("1","0"),RED,"Old grip only"),
              (("0","0"),"#999a91","Neither"), (("1","1"),"#c6c9c1","Both grips")]
    idx = 0
    for j, (key, color, title) in enumerate(styles):
        n = pairs[key]
        for i in range(n):
            x, y = 48 + idx%64*10.0, 170 + idx//64*11.0
            items.append(mark(x,y,3.71,color))
            idx += 1
        y = 180 + 46*j
        items += [mark(747,y-6,6,color), label(764,y,title,18,INK,SANS),
                  label(990,y,n,20,INK, more='text-anchor="end"')]
    return svg(1040,383,"Each dot is one matched pair of drops, grouped by outcome",items)
