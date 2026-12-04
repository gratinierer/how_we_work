#!/usr/bin/env python3
"""Generate bots-pixel-hd.svg: the pixel roster at roughly double resolution.

Sprites are drawn as layered parts on a cell grid. Each part gets a 1-cell
dark outline (painted over whatever lies beneath) and one highlight row on
top plus one shadow edge bottom/right, from a fixed 3-tone ramp per colour.

Usage: make_pixel_bots_hd.py <out.svg> [<preview.png>]
"""
import math
import struct
import sys
import zlib

# base: (light, base, dark)
RAMPS = {
    "P": ("#b3a8ff", "#8b7cf6", "#6a5ad6"),  # conductor head
    "Q": ("#6857c9", "#4b3aa8", "#33278a"),  # tailcoat
    "B": ("#7fb3f0", "#4a90e2", "#3570b8"),  # standards
    "G": ("#6fd89d", "#3dbb7a", "#2a9160"),  # spec
    "n": ("#3b4a70", "#26324f", "#18203a"),  # police navy
    "O": ("#ffc070", "#f39c34", "#c87a1e"),  # orange accent
    "Y": ("#ffe28a", "#f2c94c", "#c9a12e"),  # implementer
    "H": ("#ffb07a", "#ff8c42", "#d86a24"),  # hard hat
    "M": ("#f5a8c6", "#e57fa8", "#c05c86"),  # merger
    "L": ("#fff0b0", "#ffd166", "#d9a830"),  # gold
    "S": ("#c8ced5", "#9aa3ad", "#6f7781"),  # steel
    "N": ("#a8743c", "#8a5a2b", "#63401d"),  # leather
    "C": ("#fffaf0", "#f3e3c3", "#d9c49c"),  # paper
    "W": ("#ffffff", "#ffffff", "#dfe3ea"),  # white, face plates, gloves
    "d": ("#3a3a4a", "#2b2b3a", "#1c1c26"),  # boots, brim
}
SOLID = {"K": "#2b2b3a", "R": "#ff9aa8", "g": "#8a8f9a"}


def color(key):
    if key in SOLID:
        return SOLID[key]
    base, _, tone = key.partition(":")
    return RAMPS[base][{"+": 0, "": 1, "-": 2}[tone]]


class Canvas:
    def __init__(self):
        self.cells = {}
        self.marks = {}

    # shapes return sets of (x, y)
    @staticmethod
    def rect(x, y, w, h, r=0):
        out = set()
        for j in range(h):
            for i in range(w):
                cx, cy = i + 0.5, j + 0.5
                dx = max(r - cx, cx - (w - r), 0)
                dy = max(r - cy, cy - (h - r), 0)
                if r == 0 or dx * dx + dy * dy <= r * r:
                    out.add((x + i, y + j))
        return out

    @staticmethod
    def ellipse(cx, cy, rx, ry):
        out = set()
        for y in range(math.floor(cy - ry) - 1, math.ceil(cy + ry) + 2):
            for x in range(math.floor(cx - rx) - 1, math.ceil(cx + rx) + 2):
                if ((x + 0.5 - cx) / rx) ** 2 + ((y + 0.5 - cy) / ry) ** 2 <= 1:
                    out.add((x, y))
        return out

    @staticmethod
    def poly(pts):
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        out = set()
        for y in range(math.floor(min(ys)), math.ceil(max(ys)) + 1):
            for x in range(math.floor(min(xs)), math.ceil(max(xs)) + 1):
                px, py, inside = x + 0.5, y + 0.5, False
                for (ax, ay), (bx, by) in zip(pts, pts[1:] + pts[:1]):
                    if (ay > py) != (by > py) and px < ax + (py - ay) * (bx - ax) / (by - ay):
                        inside = not inside
                if inside:
                    out.add((x, y))
        return out

    @staticmethod
    def line(x0, y0, x1, y1):
        out = set()
        n = max(abs(x1 - x0), abs(y1 - y0), 1)
        for i in range(n + 1):
            out.add((round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n)))
        return out

    def part(self, cells, base, outline=True, shade=True):
        cells = set(cells)
        if outline:
            for x, y in cells:
                for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if (nx, ny) not in cells:
                        self.cells[(nx, ny)] = "K"
        for x, y in cells:
            key = base
            if shade and base in RAMPS:
                if (x, y - 1) not in cells:
                    key = base + ":+"
                elif (x, y + 1) not in cells or (x + 1, y) not in cells:
                    key = base + ":-"
            self.cells[(x, y)] = key

    def px(self, pts, key):
        for p in pts:
            self.cells[p] = key

    def face(self, cx, cy, w, h, plate=True):
        x0, y0 = cx - w // 2, cy - h // 2
        if plate:
            self.part(self.rect(x0, y0, w, h, 2), "W", outline=False)
        ex = max(2, w // 4)
        for x in (cx - ex - 1, cx + ex - 1):
            self.px(self.rect(x, cy - 2, 2, 2), "K")
            self.px([(x + 1, cy - 2)], "W")
        self.px([(cx - ex - 3, cy + 1), (cx - ex - 2, cy + 1)], "R")
        self.px([(cx + ex + 1, cy + 1), (cx + ex + 2, cy + 1)], "R")
        self.px([(cx - 2, cy + 1), (cx - 1, cy + 2), (cx, cy + 2), (cx + 1, cy + 1)], "K")

    def cropped(self):
        xs = [x for x, _ in self.cells]
        ys = [y for _, y in self.cells]
        x0, y0 = min(xs), min(ys)
        w, h = max(xs) - x0 + 1, max(ys) - y0 + 1
        grid = {(x - x0, y - y0): k for (x, y), k in self.cells.items()}
        marks = {k: (x - x0, y - y0) for k, (x, y) in self.marks.items()}
        return grid, w, h, marks


def conductor():
    c = Canvas()
    c.part(c.ellipse(16, 2.5, 1.6, 1.6), "L")
    c.px(c.line(16, 4, 16, 5), "K")
    c.part(c.poly([(9, 27), (23, 27), (27, 38), (20, 32), (12, 32), (5, 38)]), "Q")  # tails
    c.part(c.rect(6, 22, 3, 10), "Q")  # left arm, down
    c.part(c.rect(6, 31, 3, 2), "W")
    c.part(c.rect(12, 32, 3, 5), "d")  # legs
    c.part(c.rect(17, 32, 3, 5), "d")
    c.part(c.rect(10, 36, 5, 2, 1), "d")
    c.part(c.rect(17, 36, 5, 2, 1), "d")
    c.part(c.poly([(21, 22), (23, 24), (29, 16), (27, 14)]), "Q")  # raised arm
    c.part(c.rect(9, 20, 14, 13, 2), "Q")  # body
    c.px(c.poly([(13, 20), (19, 20), (16, 29)]), "W")  # shirt front
    c.px([(16, 24), (16, 26)], "K")
    c.part(c.poly([(12, 18.5), (16, 21), (12, 23.5)]), "L", shade=False)  # bow tie
    c.part(c.poly([(20, 18.5), (16, 21), (20, 23.5)]), "L", shade=False)
    c.px([(15, 21), (16, 21)], "L:-")
    c.part(c.rect(6, 6, 20, 13, 4), "P")  # head
    c.face(16, 12, 14, 8)
    c.part(c.ellipse(28.5, 14, 1.6, 1.6), "W")  # hand
    c.px(c.line(29, 12, 34, 5), "K")  # baton
    c.px([(35, 4)], "W:-")
    c.marks["tip"] = (35, 4)
    c.part(c.ellipse(37, 10, 1.6, 1.2), "P", shade=False)  # notes
    c.px(c.line(38, 10, 38, 6), "K")
    c.px([(39, 6)], "K")
    c.part(c.ellipse(31, 1.5, 1.6, 1.2), "P", shade=False)
    c.px(c.line(32, 1, 32, -3), "K")
    c.px([(33, -3)], "K")
    c.px([(36, 1), (37, 2), (37, 0), (38, 1), (37, 1)], "L")  # spark
    return c


def standards():
    c = Canvas()
    c.part(c.rect(7, 3, 18, 4, 1), "L")  # spirit level
    c.px(c.rect(14, 4, 4, 2), "G:+")
    c.px([(15, 4), (16, 4)], "W")
    c.part(c.rect(4, 8, 24, 25, 1), "B")  # square body
    c.px([(x, 27) for x in range(5, 27)], "B:-")
    c.face(16, 16, 18, 11)
    c.part(c.rect(28, 11, 4, 23), "C")  # ruler
    for y in range(12, 33, 2):
        c.px([(28, y)] + ([(29, y)] if y % 4 == 0 else []), "K")
    c.part(c.rect(7, 33, 7, 3, 1), "d")
    c.part(c.rect(18, 33, 7, 3, 1), "d")
    return c


def spec():
    c = Canvas()
    c.part(c.ellipse(16, 2.5, 1.6, 1.6), "G")
    c.px(c.line(16, 4, 16, 5), "K")
    c.part(c.ellipse(10, 33.5, 3.5, 1.6), "d")
    c.part(c.ellipse(22, 33.5, 3.5, 1.6), "d")
    c.part(c.ellipse(16, 19.5, 13.5, 13.5), "G")  # round body
    c.face(16, 15, 16, 10)
    c.part(c.rect(8, 22, 16, 10), "C")  # scroll paper
    c.part(c.rect(5, 21, 3, 12, 1), "C")
    c.part(c.rect(24, 21, 3, 12, 1), "C")
    for y in (24, 28):
        c.px([(10, y), (11, y + 1), (12, y), (13, y - 1)], "G:-")
        c.px([(x, y) for x in range(15, 22)], "g")
    return c


def police():
    c = Canvas()
    c.part(c.rect(5, 25, 3, 9), "n")  # left arm
    c.part(c.rect(5, 33, 3, 2), "W")
    c.part(c.rect(11, 35, 4, 3), "d")  # boots
    c.part(c.rect(17, 35, 4, 3), "d")
    c.part(c.rect(8, 24, 16, 12, 2), "n")  # body
    c.px([(8, 25), (9, 25), (10, 25), (21, 25), (22, 25), (23, 25)], "O")  # epaulettes
    c.px([(12, 27), (11, 28), (12, 28), (13, 28), (12, 29), (11, 30), (13, 30)], "L")  # badge
    c.px(c.line(17, 25, 19, 28), "O")  # cord
    c.part(c.rect(19, 28, 3, 2), "O", shade=False)  # whistle
    c.px([(x, 33) for x in range(9, 23)], "d")  # belt
    c.px([(15, 33), (16, 33)], "L")
    c.part(c.rect(7, 13, 18, 10, 3), "n")  # head
    c.face(16, 18, 14, 7)
    c.part(c.poly([(4, 4), (28, 4), (26, 11), (6, 11)]), "n")  # cap crown
    c.px([(x, 9) for x in range(7, 26)] + [(x, 10) for x in range(7, 26)], "O")  # band
    c.px([(16, 5), (15, 6), (16, 6), (17, 6), (16, 7), (15, 8), (17, 8)], "L")  # cap badge
    c.part(c.rect(5, 11, 22, 2), "d")  # peak
    c.part(c.rect(26, 14, 3, 12), "n")  # raised arm, in front of the cap edge
    c.part(c.rect(25, 8, 5, 6, 1) | {(25, 7), (27, 6), (27, 7), (29, 7)}, "W")  # stop glove
    return c


def implementer():
    c = Canvas()
    c.part(c.rect(1, 21, 5, 11, 2), "Y")  # arms
    c.part(c.rect(31, 21, 5, 11, 2), "Y")
    c.part(c.rect(9, 34, 7, 3, 1), "d")
    c.part(c.rect(21, 34, 7, 3, 1), "d")
    c.part(c.rect(5, 20, 27, 15, 3), "Y")  # stocky body
    c.px([(x, y) for x in range(6, 31) for y in (28, 29, 30)], "N")  # tool belt
    c.part(c.rect(8, 27, 4, 5), "N")
    c.part(c.rect(25, 27, 4, 5), "N")
    c.px([(15, 25), (15, 26), (15, 27)], "S")  # screwdriver
    c.px([(15, 28), (15, 29)], "O")
    c.px([(19, 26), (20, 26), (21, 26)], "S")  # hammer
    c.px([(20, 27), (20, 28), (20, 29)], "N:+")
    c.part(c.rect(9, 10, 19, 10, 3), "Y")  # head
    c.face(18, 15, 14, 7)
    dome = {p for p in c.ellipse(18.5, 8, 10, 6.5) if p[1] <= 9}
    c.part(dome, "H")
    c.part(c.rect(6, 9, 25, 2), "H")
    c.px(c.line(18, 3, 18, 8), "H:+")
    wrench = c.poly([(33, 31), (35, 31), (38, 20), (36, 20)]) | (c.ellipse(37.5, 17.5, 3, 3) - c.rect(36, 13, 3, 4))
    c.part(wrench, "S")
    return c


def merger():
    c = Canvas()
    c.part(c.rect(11, 35, 14, 2, 1), "d")
    c.part(c.rect(15, 33, 6, 2), "d")
    c.part(c.poly([(8, 12), (12, 12), (18, 22), (14, 22)]), "M")  # necks
    c.part(c.poly([(28, 12), (24, 12), (18, 22), (22, 22)]), "M")
    c.part(c.poly([(4, 20), (32, 20), (22, 34), (14, 34)]), "M")  # funnel
    c.px(c.line(10, 23, 17, 29) | c.line(26, 23, 19, 29) | c.line(18, 29, 18, 32), "M:-")
    c.part(c.ellipse(9, 7.5, 7, 6), "M")  # heads
    c.part(c.ellipse(27, 7.5, 7, 6), "M")
    c.face(9, 8, 8, 6, plate=False)
    c.face(27, 8, 8, 6, plate=False)
    return c


CAST = [  # builder, label, line 1, line 2
    (conductor, "Main agent", "conductor, tailcoat, baton", "tall, purple, bow tie"),
    (standards, "Reviewer: Standards", "square block, level, ruler", "blue"),
    (spec, "Reviewer: Spec", "round ball, checklist scroll", "green"),
    (police, "Reviewer: Security", "police, stop hand", "navy, orange accents"),
    (implementer, "Implementer", "stocky, hard hat, belt, wrench", "yellow, one per ticket"),
    (merger, "Merger", "two heads, one funnel (Y)", "pink"),
]


def sprite_svg(grid, w, h, x0, y0, cell):
    out = [f'  <g class="px" transform="translate({x0} {y0})">']
    for y in range(h):
        line, x = [], 0
        while x < w:
            k = grid.get((x, y))
            if k is None:
                x += 1
                continue
            run = 1
            while grid.get((x + run, y)) == k:
                run += 1
            line.append(f'<rect x="{x * cell}" y="{y * cell}" width="{run * cell}" height="{cell}" fill="{color(k)}"/>')
            x += run
        if line:
            out.append("    " + "".join(line))
    out.append("  </g>")
    return "\n".join(out)


def dotted(points, step=10, size=3):
    out = []
    for (ax, ay), (bx, by) in zip(points, points[1:]):
        n = max(1, int(max(abs(bx - ax), abs(by - ay)) // step))
        for i in range(n):
            out.append(f'<rect x="{round(ax + (bx - ax) * i / n)}" y="{round(ay + (by - ay) * i / n)}" width="{size}" height="{size}" fill="#7a7a8a"/>')
    return '  <g class="px">' + "".join(out) + "</g>"


def build():
    W, H = 1000, 760
    cell, small = 4, 2
    sprites = [(b(), label, l1, l2) for b, label, l1, l2 in CAST]
    sprites = [(c.cropped(), label, l1, l2) for c, label, l1, l2 in sprites]
    p = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="sans-serif">',
        "  <title>Bot character sheet (pixel HD): story 2 dev-process movie</title>",
        "  <desc>Generated pixel-art sprites at about double the grid of bots-pixel.svg; one silhouette per role, 1-cell outline, three tones per colour.</desc>",
        "  <style>",
        "    .px rect { shape-rendering: crispEdges; }",
        "    .h1 { font-size: 24px; font-weight: bold; fill: #2b2b3a; }",
        "    .h2 { font-size: 16px; font-weight: bold; fill: #2b2b3a; }",
        "    .lbl { font-size: 15px; font-weight: bold; fill: #2b2b3a; text-anchor: middle; }",
        "    .sub { font-size: 12px; fill: #5a5a6a; text-anchor: middle; }",
        "    .note { font-size: 12px; fill: #5a5a6a; }",
        "  </style>",
        f'  <rect x="0" y="0" width="{W}" height="{H}" fill="#fbfaf6"/>',
        '  <text x="30" y="40" class="h1">Bot character sheet (pixel HD)</text>',
        '  <text x="30" y="62" class="note">Same roster as bots-pixel.svg at about twice the grid (one cell = 4 px, sub-agents 2 px): 1-cell outline, highlight and shadow tone per colour.</text>',
        '  <text x="30" y="100" class="h2">The cast</text>',
    ]
    total = sum(s[0][1] * cell for s in sprites)
    gap = (940 - total) / (len(sprites) - 1)
    x = 30
    base = 300
    tip = None
    for (grid, w, h, marks), label, l1, l2 in sprites:
        x0, y0 = round(x), base - h * cell
        p.append(sprite_svg(grid, w, h, x0, y0, cell))
        cx = x0 + w * cell // 2
        p.append(f'  <text x="{cx}" y="{base + 22}" class="lbl">{label}</text>')
        p.append(f'  <text x="{cx}" y="{base + 39}" class="sub">{l1}</text>')
        p.append(f'  <text x="{cx}" y="{base + 54}" class="sub">{l2}</text>')
        x += w * cell + gap

    p += [
        '  <rect x="30" y="378" width="940" height="2" fill="#e2ded4"/>',
        '  <text x="30" y="410" class="h2">Spawning sub-agents (the review-code climax pose)</text>',
        '  <text x="30" y="430" class="note">Sub-agents are half-size sprites on a dotted line from the conductor&#8217;s baton; the report card flies back on a solid line.</text>',
    ]
    (grid, w, h, marks), *_ = sprites[0]
    px0, py0 = 80, 625 - h * cell
    p.append(sprite_svg(grid, w, h, px0, py0, cell))
    p.append(f'  <text x="{px0 + 64}" y="648" class="lbl">parent</text>')
    tx, ty = px0 + marks["tip"][0] * cell + 2, py0 + marks["tip"][1] * cell + 2
    kids = [(sprites[1], 420, 470, "Standards"), (sprites[2], 545, 485, "Spec"), (sprites[3], 670, 500, "Security")]
    for ((g, kw, kh, _), *_), cx, top, label in kids:
        p.append(dotted([(tx, ty), (tx + 50, ty - 15), (cx, top - 6)]))
        p.append(sprite_svg(g, kw, kh, cx - kw * small // 2, top, small))
        p.append(f'  <text x="{cx}" y="{top + kh * small + 16}" class="sub">{label}</text>')
    p += [
        '  <g class="px" transform="translate(800 470)">',
        '    <rect x="0" y="0" width="150" height="90" fill="#2b2b3a"/>',
        '    <rect x="3" y="3" width="144" height="84" fill="#ffffff"/>',
        '    <rect x="12" y="34" width="12" height="12" fill="#4a90e2"/>',
        '    <rect x="12" y="52" width="12" height="12" fill="#3dbb7a"/>',
        '    <rect x="12" y="70" width="12" height="12" fill="#26324f"/>',
        "  </g>",
        '  <text x="812" y="492" class="note" style="font-weight:bold;fill:#2b2b3a">report card</text>',
        '  <text x="830" y="515" class="note">Standards: 1</text>',
        '  <text x="830" y="533" class="note">Spec: 0</text>',
        '  <text x="830" y="551" class="note">Security: 0</text>',
        '  <g class="px" fill="#7a7a8a">',
        '    <rect x="873" y="560" width="3" height="118"/>',
        '    <rect x="250" y="675" width="626" height="3"/>',
        '    <rect x="250" y="610" width="3" height="68"/>',
        '    <rect x="242" y="610" width="19" height="3"/>',
        '    <rect x="245" y="606" width="13" height="3"/>',
        '    <rect x="249" y="602" width="5" height="3"/>',
        "  </g>",
        '  <text x="500" y="710" class="sub">reports land back with the parent, which writes code-review.md (counts are placeholders)</text>',
        "</svg>",
    ]
    return "\n".join(p) + "\n", sprites


def preview(path, sprites, scale=4):
    gap = 4
    width = sum(s[0][1] + gap for s in sprites)
    height = max(s[0][2] for s in sprites)
    bg = (251, 250, 246)
    img = [[bg] * width for _ in range(height)]
    x0 = 0
    for (grid, w, h, _), *_ in sprites:
        for (x, y), k in grid.items():
            hx = color(k)
            img[height - h + y][x0 + x] = (int(hx[1:3], 16), int(hx[3:5], 16), int(hx[5:7], 16))
        x0 += w + gap
    raw = b"".join((b"\x00" + b"".join(bytes(c) * scale for c in row)) * scale for row in img)

    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)

    png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", width * scale, height * scale, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b"")
    open(path, "wb").write(png)


if __name__ == "__main__":
    svg, sprites = build()
    open(sys.argv[1], "w").write(svg)
    for (g, w, h, _), label, *_ in sprites:
        print(f"{label}: {w}x{h} cells")
    if len(sys.argv) > 2:
        preview(sys.argv[2], sprites)
