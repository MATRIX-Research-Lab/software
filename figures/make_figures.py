#!/usr/bin/env python3
"""Draw the result figures of the site from figures/data/ and write them to assets/figures/.

Run from any folder: python3 figures/make_figures.py   (requires fontTools and brotli)

Color rule: coral is positive, teal is negative. A filled point has an adjusted p-value below
0.05. Text is converted to outlines, so the figures look the same on every computer.
"""
import csv, html, math
from collections import defaultdict
from pathlib import Path
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
DATA, OUT = ROOT / "figures/data", ROOT / "assets/figures"
TEXT, MUTED, FAINT, LINE, WHITE, POS, NEG = "#1d2a31", "#586670", "#c3cbd0", "#dfe4e7", "#ffffff", "#d8604f", "#23868d"
FONT = TTFont(ROOT / "assets/fonts/ibm-plex-sans-400-latin.woff2")
GLYPHS, CMAP, UPM = FONT.getGlyphSet(location={"wght": 500}), FONT.getBestCmap(), FONT["head"].unitsPerEm
sign = lambda v: POS if v > 0 else NEG


def rows(name):
    return list(csv.DictReader(open(DATA / name, encoding="utf-8")))


def text(x, y, s, size=15, anchor="start", color=TEXT, angle=0, halo=False):
    names = [CMAP.get(ord(c), CMAP[ord("-")]) for c in s]
    k = size / UPM; width = sum(GLYPHS[n].width for n in names) * k
    x0 = {"start": 0, "middle": -width / 2, "end": -width}[anchor]; d = ""
    for n in names:
        pen = SVGPathPen(GLYPHS, lambda v: f"{v:.1f}"); GLYPHS[n].draw(TransformPen(pen, (k, 0, 0, -k, x0, 0))); d += pen.getCommands(); x0 += GLYPHS[n].width * k
    edge = f' stroke="{WHITE}" stroke-width="5" paint-order="stroke" stroke-linejoin="round"' if halo else ""
    return f'<path transform="translate({x:.1f} {y:.1f}) rotate({angle})" d="{d}" fill="{color}"{edge}/>'


def line(x1, y1, x2, y2, color, width=1, opacity=1):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{width}" opacity="{opacity}"/>'


def dot(x, y, r, fill, stroke=None):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}"' + (f' stroke="{stroke}" stroke-width="1.75"' if stroke else "") + "/>"


def save(name, w, h, body):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{name}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}</svg>\n', encoding="utf-8")


def ancombc():
    d = sorted(rows("ancombc.csv"), key=lambda r: float(r["lfc"])); v = [(r["taxon"], float(r["lfc"]), float(r["se"]), float(r["q"])) for r in d]
    lim = max(abs(l) + 1.96 * s for _, l, s, _ in v)
    y = lambda t: 50 - t / lim * 46; b = line(0, 50, 560, 50, LINE)
    for i, (_, l, s, q) in enumerate(v):
        x = 14 + i * 532 / (len(v) - 1); c = sign(l)
        b += line(x, y(l - 1.96 * s), x, y(l + 1.96 * s), c, 1.5, .55) + dot(x, y(l), 4.5, c if q < .05 else WHITE, c)
    save("ancombc-small", 560, 100, b)
    x = lambda t: 520 + t / .8 * 290; row = 23; h = row * len(v); b = line(520, 0, 520, h, FAINT)
    for t in (-.8, -.4, .4, .8): b += line(x(t), 0, x(t), h, LINE)
    for i, (n, l, s, q) in enumerate(reversed(v)):
        yy = 12 + i * row; c = sign(l); b += text(206, yy + 5, n, 14.5, "end") + line(x(l - 1.96 * s), yy, x(l + 1.96 * s), yy, c, 1.75, .6) + dot(x(l), yy, 5, c if q < .05 else WHITE, c)
    for t in (-.8, -.4, 0, .4, .8): b += text(x(t), h + 20, f"{t:g}".replace("-", "\u2212"), 14, "middle", MUTED)
    b += text(520, h + 44, "Log fold change, obese versus lean", 14.5, "middle", MUTED); save("ancombc", 820, h + 54, b)
    x = lambda t: 266 + t / .8 * 104; b = line(266, 0, 266, h, FAINT) + "".join(line(x(t), 0, x(t), h, LINE) for t in (-.8, -.4, .4, .8))
    for i, (n, l, s, q) in enumerate(reversed(v)):
        yy = 12 + i * row; c = sign(l); b += text(154, yy + 5, n, 12.5, "end") + line(x(l - 1.96 * s), yy, x(l + 1.96 * s), yy, c, 1.75, .6) + dot(x(l), yy, 4.5, c if q < .05 else WHITE, c)
    for t in (-.8, 0, .8): b += text(x(t), h + 20, f"{t:g}".replace("-", "\u2212"), 13, "middle", MUTED)
    save("ancombc-phone", 380, h + 46, b + text(266, h + 40, "Log fold change", 13, "middle", MUTED))


def ancombc2():
    d = [(r["taxon"], float(r["overweight"]), float(r["obese"]), r["significant"] == "TRUE") for r in rows("ancombc2.csv")]
    for name, w, X, size in (("ancombc2", 820, (70, 310, 550), 15), ("ancombc2-phone", 380, (34, 122, 210), 12.5)):
        y = lambda t: 190 - t / .5 * 170; b = "".join(line(x, 14, x, 366, LINE) for x in X) + line(X[0], y(0), X[2], y(0), FAINT)
        for n, a, c, s in sorted(d, key=lambda r: r[3]):
            col = sign(c) if s else FAINT; p = list(zip(X, (y(0), y(a), y(c))))
            b += f'<path d="M' + "L".join(f"{u:.1f} {w:.1f}" for u, w in p) + f'" fill="none" stroke="{col}" stroke-width="{2.75 if s else 1.25}"/>'
            if s: b += "".join(dot(u, w, 5, col) for u, w in p[1:]) + text(X[2] + 14, y(c) + 5, n, size + .5)
        for x, t in zip(X, ("Lean", "Overweight", "Obese")): b += text(x, 392, t, size, "middle", MUTED)
        for t in (-.4, 0, .4): b += text(X[0] - 12, y(t) + 5, f"{t:g}".replace("-", "\u2212"), size - 1, "end", MUTED)
        save(name, w, 402, b)


def secom():
    e = [(r["taxon_1"], r["taxon_2"], float(r["r"])) for r in rows("secom.csv")]; names = sorted({n for a, c, _ in e for n in (a, c)}); pos = {n: i for i, n in enumerate(names)}
    def arcs(x, base, top, lo, scale, width):
        b = ""
        for a, c, r in sorted(e, key=lambda t: abs(t[2])):
            x1, x2 = sorted((x(pos[a]), x(pos[c]))); w = (x2 - x1) / 2; b += f'<path d="M{x1:.1f} {base}A{w:.1f} {min(top, lo + w * scale):.1f} 0 0 1 {x2:.1f} {base}" fill="none" stroke="{sign(r)}" stroke-width="{width * (.8 + (abs(r) - .3) * 7):.2f}" opacity=".8"/>'
        return b
    x = lambda i: 14 + i * 532 / (len(names) - 1); save("secom-small", 560, 100, arcs(x, 94, 88, 10, .42, 1) + "".join(dot(x(i), 94, 3.6, TEXT) for i in range(len(names))))
    x = lambda i: 118 + i * 684 / (len(names) - 1)
    save("secom", 820, 436, arcs(x, 262, 250, 14, .82, 1.35) + "".join(dot(x(i), 262, 5, TEXT) + text(x(i) + 5, 284, n, 14.5, "end", angle=-48) for i, n in enumerate(names)))
    y = lambda i: 14 + i * 24; b = ""   # phone: names in a column, arcs to the right
    for a, c, r in sorted(e, key=lambda t: abs(t[2])):
        y1, y2 = sorted((y(pos[a]), y(pos[c]))); w = (y2 - y1) / 2; b += f'<path d="M172 {y1:.1f}A{min(196, 10 + w * .95):.1f} {w:.1f} 0 0 1 172 {y2:.1f}" fill="none" stroke="{sign(r)}" stroke-width="{1.2 * (.8 + (abs(r) - .3) * 7):.2f}" opacity=".8"/>'
    save("secom-phone", 380, 24 * len(names) + 4, b + "".join(dot(172, y(i), 4.5, TEXT) + text(162, y(i) + 5, n, 12.5, "end") for i, n in enumerate(names)))


def metvae():
    N = {r["metabolite"]: (float(r["x"]), float(r["y"]), r["cluster"]) for r in rows("metvae_nodes.csv")}; E = [(r["metabolite_1"], r["metabolite_2"], float(r["r"])) for r in rows("metvae_edges.csv")]
    C = defaultdict(list); [C[v[2]].append(n) for n, v in N.items()]
    def net(P, width, r, op):
        return "".join(line(*P[a], *P[c], sign(w), width, op if w > 0 else .95) for a, c, w in E if a in P and c in P) + "".join(dot(*p, r, TEXT) for p in P.values())
    span = lambda v, k: (min(N[n][k] for n in v), max(N[n][k] for n in v))
    big = sorted((v for v in C.values() if len(v) >= 4), key=len, reverse=True); size = [min(118, 20 + 9.5 * math.sqrt(len(v))) for v in big]; gap = (560 - sum(size)) / len(big); P, x0 = {}, gap / 2
    for v, s in zip(big, size):
        (a, c), (e, f) = span(v, 0), span(v, 1)
        for n in v: P[n] = (x0 + s / 2 + (N[n][0] - (a + c) / 2) / max(c - a, 1e-9) * (s - 8), 50 + (N[n][1] - (e + f) / 2) / max(f - e, 1e-9) * (min(s, 100) - 10))
        x0 += s + gap
    save("metvae-small", 560, 100, net(P, .7, 2.2, .35))
    (a, c), (e, f) = span(N, 0), span(N, 1)
    for name, w, h, r, size in (("metvae", 820, 420, 3.3, 15), ("metvae-phone", 380, 440, 2.6, 12.5)):
        P = {n: (20 + (v[0] - a) / (c - a) * (w - 40), 28 + (v[1] - e) / (f - e) * (h - 48)) for n, v in N.items()}; b = net(P, 1, r, .35)
        for key, label in (("C52:3 TAG", "Glycerolipids and cholesteryl esters"), ("serine", "Amino acids and related"), ("guanosine", "Nucleosides")):
            v = [P[n] for n in C[N[key][2]]]; core = sorted(v, key=lambda p: math.dist(p, P[key]))[:max(4, len(v) * 2 // 3)]
            top, phone = min(p[1] for p in core) - 13, w < 400
            if phone and key == "guanosine": b += text(min(p[0] for p in core) - 10, top, label, size, halo=True)
            else: b += text(min(sum(p[0] for p in core) / len(core), w - (11.2 if phone else 9.4) * size), top, label, size, "middle", halo=True)
        save(name, w, h, b)


def triger():
    M = []
    for k in (1, 2):
        d = list(csv.reader(open(DATA / f"triger_module{k}.csv", encoding="utf-8"))); m = [[float(v) for v in r[1:]] for r in d[1:]]; v = [1.0] * len(m[0])
        for _ in range(100):   # leading singular vectors, used only to order rows and columns
            u = [sum(a * c for a, c in zip(r, v)) for r in m]; v = [sum(u[i] * m[i][j] for i in range(len(m))) for j in range(len(v))]; z = math.sqrt(sum(a * a for a in v)); v = [a / z for a in v]
        I, J = sorted(range(len(u)), key=lambda i: -u[i]), sorted(range(len(v)), key=lambda j: -v[j]); M.append(([d[i + 1][0] for i in I], [[m[i][j] for j in J] for i in I]))
    top = max(abs(v) for _, m in M for r in m for v in r)
    cells = lambda m, x, y, w, h: "".join(f'<rect x="{x + j * w:.2f}" y="{y + i * h:.2f}" width="{w - 1.2:.2f}" height="{h - 1.2:.2f}" rx="1" fill="{sign(v)}" opacity="{.06 + .94 * abs(v) / top:.2f}"/>' for i, r in enumerate(m) for j, v in enumerate(r))
    w = 538 / sum(len(m[0]) for _, m in M); save("triger-small", 560, 100, cells(M[0][1], 0, 0, w, 10) + cells(M[1][1], len(M[0][1][0]) * w + 22, 0, w, 100 / 11))
    b = ""; w, h, x2 = 10, 24, 324
    for (names, m), x, side in ((M[0], 132, "end"), (M[1], x2, "start")):
        n = len(m[0]); edge = x - 10 if side == "end" else x + n * w + 9; b += cells(m, x, 34, w, h) + "".join(text(edge, 34 + i * h + 17, g, 14.5, side) for i, g in enumerate(names))
        b += text(x, 18, f"Module {1 if side == 'end' else 2}", 15.5) + text(x, 34 + len(m) * h + 20, f"{n} metabolites", 14, "start", MUTED)
    save("triger", 820, 330, b)
    b, y = "", 0
    for k, (names, m) in enumerate(M):
        n, w, h = len(m[0]), 240 / len(m[0]), 22; b += text(136, y + 14, f"Module {k + 1}: {n} metabolites", 13) + cells(m, 136, y + 26, w, h) + "".join(text(126, y + 26 + i * h + 15, g, 12.5, "end") for i, g in enumerate(names)); y += 26 + len(m) * h + 24
    save("triger-phone", 380, y - 20, b)


if __name__ == "__main__":
    for draw in (ancombc, ancombc2, secom, metvae, triger): draw()
    print("wrote", len(list(OUT.glob("*.svg"))), "figures to", OUT)
