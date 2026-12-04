"""The bots of 01's HD pixel sheet, as Pillow images for the render.

Sprites are drawn as layered parts on a cell grid, the same parts at any scale: a part's shape
is laid out in cells and filled at SCALE native pixels per cell (half size for sub-agents), so
curves, outlines and faces come out finer than the cells. Each part gets a 1-pixel dark
outline (painted over whatever lies beneath), a highlight on its top and left edges and a
shadow on its bottom and right edges, from a fixed 3-tone ramp per colour.

Every bot has hands. In the rest pose it holds its role's tool; in the carry pose both arms
go up and its gloves hold whatever it carries above its head, so the face stays readable.
"""
import functools
import math

from PIL import Image

SCALE = 2.5  # native pixels per cell at full size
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
DARK = (24, 24, 38)  # what a switched-off bot fades towards
ASLEEP = 0.6  # how far it fades


def rgb(key):
    hexa = SOLID[key] if key in SOLID else RAMPS[key.partition(":")[0]][{"+": 0, "": 1, "-": 2}[key.partition(":")[2]]]
    return tuple(int(hexa[i:i + 2], 16) for i in (1, 3, 5))


class Canvas:
    """Shapes are given in cells and return the set of native pixels (x, y) they cover."""

    def __init__(self, k, awake=True):
        self.k = k
        self.cells = {}
        self.marks = {}
        self.awake = awake

    def area(self, x0, y0, x1, y1, inside):
        """The pixels whose centres, in cells, lie in the box (x0, y0)-(x1, y1) and inside."""
        out = set()
        for y in range(math.floor(y0 * self.k), math.ceil(y1 * self.k)):
            for x in range(math.floor(x0 * self.k), math.ceil(x1 * self.k)):
                if inside((x + 0.5) / self.k, (y + 0.5) / self.k):
                    out.add((x, y))
        return out

    def rect(self, x, y, w, h, r=0):
        def inside(u, v):
            u, v = u - x, v - y
            dx, dy = max(r - u, u - (w - r), 0), max(r - v, v - (h - r), 0)
            return 0 <= u < w and 0 <= v < h and dx * dx + dy * dy <= r * r
        return self.area(x, y, x + w, y + h, inside)

    def ellipse(self, cx, cy, rx, ry):
        return self.area(cx - rx, cy - ry, cx + rx, cy + ry,
                         lambda u, v: ((u - cx) / rx) ** 2 + ((v - cy) / ry) ** 2 <= 1)

    def poly(self, pts):
        def inside(px, py):
            hit = False
            for (ax, ay), (bx, by) in zip(pts, pts[1:] + pts[:1]):
                if (ay > py) != (by > py) and px < ax + (py - ay) * (bx - ax) / (by - ay):
                    hit = not hit
            return hit
        return self.area(min(p[0] for p in pts), min(p[1] for p in pts),
                         max(p[0] for p in pts), max(p[1] for p in pts), inside)

    def stroke(self, pts, width=0.8):
        """A line through points given in cells, width cells thick (at least one pixel)."""
        half = max(width / 2, 0.5 / self.k)
        out = set()
        for (ax, ay), (bx, by) in zip(pts, pts[1:]):
            def near(u, v):
                dx, dy = bx - ax, by - ay
                s = min(max(((u - ax) * dx + (v - ay) * dy) / (dx * dx + dy * dy or 1), 0), 1)
                return math.dist((u, v), (ax + s * dx, ay + s * dy)) <= half
            out |= self.area(min(ax, bx) - half, min(ay, by) - half, max(ax, bx) + half, max(ay, by) + half, near)
        return out

    def line(self, x0, y0, x1, y1):
        """A line from cell (x0, y0) to cell (x1, y1), through their centres."""
        return self.stroke([(x0 + 0.5, y0 + 0.5), (x1 + 0.5, y1 + 0.5)])

    def dots(self, pts):
        """Whole cells."""
        return set().union(*(self.rect(x, y, 1, 1) for x, y in pts))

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
                if (x, y - 1) not in cells or (x - 1, y) not in cells:
                    key = base + ":+"
                elif (x, y + 1) not in cells or (x + 1, y) not in cells:
                    key = base + ":-"
            self.cells[(x, y)] = key

    def px(self, cells, key):
        for p in cells:
            self.cells[p] = key

    def face(self, cx, cy, w, h, plate=True):
        """Eyes with a shine (shut while switched off), cheeks and a smile, on a plate or not."""
        if plate:
            self.part(self.rect(cx - w // 2, cy - h // 2, w, h, 2), "W", outline=False)
        ex = max(2, w // 4)
        for x in (cx - ex, cx + ex):
            if self.awake:
                self.px(self.ellipse(x, cy - 1, 1.0, 1.3), "K")
                self.px(self.ellipse(x - 0.35, cy - 1.5, 0.35, 0.35), "W")
            else:
                self.px(self.stroke([(x - 1.1, cy - 0.6), (x, cy - 0.2), (x + 1.1, cy - 0.6)], 0.5), "K")
        for x in (cx - ex - 2, cx + ex + 2):
            self.px(self.ellipse(x, cy + 1.5, 1.0, 0.55), "R")
        self.px(self.stroke([(cx - 1.6, cy + 1.4), (cx - 0.6, cy + 2.4), (cx + 0.6, cy + 2.4), (cx + 1.6, cy + 1.4)],
                            0.5), "K")

    def glove(self, x, y):
        """A white glove, its centre at cell (x, y)."""
        self.part(self.rect(x - 1, y - 1, 3, 3, 1), "W")

    def arms_up(self, left, right, shoulder, colour, top=-3):
        """The carry pose: both arms straight up from the shoulders, gloves at the top.

        Marks "grip": where the bottom edge of the carried thing sits, centred between the gloves.
        """
        for x in (left, right):
            self.part(self.rect(x - 1, top + 1, 3, shoulder - top), colour)
            self.glove(x, top)
        self.marks["grip"] = ((left + right) / 2 + 0.5, top)


def conductor(c, carry):
    c.part(c.ellipse(16, 2.5, 1.6, 1.6), "L")
    c.px(c.line(16, 4, 16, 5), "K")
    c.part(c.poly([(9, 27), (23, 27), (27, 38), (20, 32), (12, 32), (5, 38)]), "Q")  # tails
    if not carry:
        c.part(c.rect(6, 22, 3, 10), "Q")  # left arm, down
        c.glove(7, 32)
    c.part(c.rect(12, 32, 3, 5), "d")  # legs
    c.part(c.rect(17, 32, 3, 5), "d")
    c.part(c.rect(10, 36, 5, 2, 1), "d")
    c.part(c.rect(17, 36, 5, 2, 1), "d")
    if not carry:
        c.part(c.poly([(21, 22), (23, 24), (29, 16), (27, 14)]), "Q")  # raised arm
    c.part(c.rect(9, 20, 14, 13, 2), "Q")  # body
    c.px(c.poly([(13, 20), (19, 20), (16, 29)]), "W")  # shirt front
    c.px(c.dots([(16, 24), (16, 26)]), "K")
    c.part(c.poly([(12, 18.5), (16, 21), (12, 23.5)]), "L", shade=False)  # bow tie
    c.part(c.poly([(20, 18.5), (16, 21), (20, 23.5)]), "L", shade=False)
    c.px(c.dots([(15, 21), (16, 21)]), "L:-")
    c.part(c.rect(6, 6, 20, 13, 4), "P")  # head
    c.face(16, 12, 14, 8)
    if carry:
        c.arms_up(4, 27, 23, "Q")
        return
    c.glove(28, 14)  # hand
    c.px(c.line(29, 12, 34, 5), "K")  # baton
    c.px(c.dots([(35, 4)]), "W:-")
    c.marks["tip"] = (35.5, 4.5)
    c.part(c.ellipse(37, 10, 1.6, 1.2), "P", shade=False)  # notes
    c.px(c.line(38, 10, 38, 6), "K")
    c.px(c.dots([(39, 6)]), "K")
    c.part(c.ellipse(31, 1.5, 1.6, 1.2), "P", shade=False)
    c.px(c.line(32, 1, 32, -3), "K")
    c.px(c.dots([(33, -3)]), "K")
    c.px(c.dots([(36, 1), (37, 2), (37, 0), (38, 1), (37, 1)]), "L")  # spark


def standards(c, carry):
    c.part(c.rect(7, 3, 18, 4, 1), "L")  # spirit level
    c.px(c.rect(14, 4, 4, 2), "G:+")
    c.px(c.dots([(15, 4), (16, 4)]), "W")
    if carry:
        c.arms_up(1, 30, 20, "B", top=0)
    else:
        c.part(c.rect(1, 17, 3, 9), "B")  # left arm, down
        c.glove(2, 26)
    c.part(c.rect(4, 8, 24, 25, 1), "B")  # square body
    c.px(c.dots([(x, 27) for x in range(5, 27)]), "B:-")
    c.face(16, 16, 18, 11)
    if not carry:
        c.part(c.rect(28, 11, 4, 23), "C")  # ruler
        for y in range(12, 33, 2):
            c.px(c.dots([(28, y)] + ([(29, y)] if y % 4 == 0 else [])), "K")
        c.glove(28, 22)  # holding it
    c.part(c.rect(7, 33, 7, 3, 1), "d")
    c.part(c.rect(18, 33, 7, 3, 1), "d")


def spec(c, carry):
    c.part(c.ellipse(16, 2.5, 1.6, 1.6), "G")
    c.px(c.line(16, 4, 16, 5), "K")
    c.part(c.ellipse(10, 33.5, 3.5, 1.6), "d")
    c.part(c.ellipse(22, 33.5, 3.5, 1.6), "d")
    if carry:
        c.arms_up(2, 30, 20, "G", top=0)
    c.part(c.ellipse(16, 19.5, 13.5, 13.5), "G")  # round body
    c.face(16, 15, 16, 10)
    if carry:
        return
    c.part(c.rect(8, 22, 16, 10), "C")  # scroll paper
    c.part(c.rect(5, 21, 3, 12, 1), "C")
    c.part(c.rect(24, 21, 3, 12, 1), "C")
    for y in (24, 28):
        c.px(c.dots([(10, y), (11, y + 1), (12, y), (13, y - 1)]), "G:-")
        c.px(c.dots([(x, y) for x in range(15, 22)]), "g")
    c.glove(5, 27)  # holding the scroll
    c.glove(26, 27)


def police(c, carry):
    if not carry:
        c.part(c.rect(5, 25, 3, 9), "n")  # left arm
        c.glove(6, 34)
    c.part(c.rect(11, 35, 4, 3), "d")  # boots
    c.part(c.rect(17, 35, 4, 3), "d")
    c.part(c.rect(8, 24, 16, 12, 2), "n")  # body
    c.px(c.dots([(8, 25), (9, 25), (10, 25), (21, 25), (22, 25), (23, 25)]), "O")  # epaulettes
    c.px(c.dots([(12, 27), (11, 28), (12, 28), (13, 28), (12, 29), (11, 30), (13, 30)]), "L")  # badge
    c.px(c.line(17, 25, 19, 28), "O")  # cord
    c.part(c.rect(19, 28, 3, 2), "O", shade=False)  # whistle
    c.px(c.dots([(x, 33) for x in range(9, 23)]), "d")  # belt
    c.px(c.dots([(15, 33), (16, 33)]), "L")
    c.part(c.rect(7, 13, 18, 10, 3), "n")  # head
    c.face(16, 18, 14, 7)
    c.part(c.poly([(4, 4), (28, 4), (26, 11), (6, 11)]), "n")  # cap crown
    c.px(c.dots([(x, 9) for x in range(7, 26)] + [(x, 10) for x in range(7, 26)]), "O")  # band
    c.px(c.dots([(16, 5), (15, 6), (16, 6), (17, 6), (16, 7), (15, 8), (17, 8)]), "L")  # cap badge
    c.part(c.rect(5, 11, 22, 2), "d")  # peak
    if carry:
        c.arms_up(4, 28, 26, "n", top=1)
        return
    c.part(c.rect(26, 14, 3, 12), "n")  # raised arm, in front of the cap edge
    c.part(c.rect(25, 8, 5, 6, 1) | c.dots([(25, 7), (27, 6), (27, 7), (29, 7)]), "W")  # stop glove


def implementer(c, carry):
    if carry:
        c.arms_up(3, 33, 22, "Y", top=2)
    else:
        c.part(c.rect(1, 21, 5, 11, 2), "Y")  # arms
        c.part(c.rect(31, 21, 5, 11, 2), "Y")
        c.glove(3, 31)
    c.part(c.rect(9, 34, 7, 3, 1), "d")
    c.part(c.rect(21, 34, 7, 3, 1), "d")
    c.part(c.rect(5, 20, 27, 15, 3), "Y")  # stocky body
    c.px(c.dots([(x, y) for x in range(6, 31) for y in (28, 29, 30)]), "N")  # tool belt
    c.part(c.rect(8, 27, 4, 5), "N")
    c.part(c.rect(25, 27, 4, 5), "N")
    c.px(c.dots([(15, 25), (15, 26), (15, 27)]), "S")  # screwdriver
    c.px(c.dots([(15, 28), (15, 29)]), "O")
    c.px(c.dots([(19, 26), (20, 26), (21, 26)]), "S")  # hammer
    c.px(c.dots([(20, 27), (20, 28), (20, 29)]), "N:+")
    c.part(c.rect(9, 10, 19, 10, 3), "Y")  # head
    c.face(18, 15, 14, 7)
    dome = {p for p in c.ellipse(18.5, 8, 10, 6.5) if p[1] < 10 * c.k}
    c.part(dome, "H")
    c.part(c.rect(6, 9, 25, 2), "H")
    c.px(c.line(18, 3, 18, 8), "H:+")
    if not carry:
        wrench = c.poly([(33, 31), (35, 31), (38, 20), (36, 20)]) | (c.ellipse(37.5, 17.5, 3, 3) - c.rect(36, 13, 3, 4))
        c.part(wrench, "S")
        c.glove(34, 30)  # holding it


def merger(c, carry):
    """Two short, chunky heads on one funnel (01's verdict: not lollipops)."""
    c.part(c.rect(11, 35, 14, 2, 1), "d")
    c.part(c.rect(15, 33, 6, 2), "d")
    if carry:
        c.arms_up(15, 21, 22, "M", top=1)
    else:
        c.part(c.rect(1, 21, 3, 7), "M")  # arms, down
        c.part(c.rect(32, 21, 3, 7), "M")
        c.glove(2, 28)
        c.glove(33, 28)
    c.part(c.poly([(10, 15), (14, 15), (18, 22), (14, 22)]), "M")  # short necks
    c.part(c.poly([(26, 15), (22, 15), (18, 22), (22, 22)]), "M")
    c.part(c.poly([(3, 20), (33, 20), (22, 34), (14, 34)]), "M")  # funnel
    c.px(c.line(10, 23, 17, 29) | c.line(26, 23, 19, 29) | c.line(18, 29, 18, 32), "M:-")
    c.part(c.rect(1, 5, 14, 11, 4), "M")  # heads
    c.part(c.rect(21, 5, 14, 11, 4), "M")
    c.face(8, 10, 10, 6, plate=False)
    c.face(28, 10, 10, 6, plate=False)


ROLES = {"conductor": conductor, "standards": standards, "spec": spec, "security": police,
         "implementer": implementer, "merger": merger}


@functools.cache
def sprite(role, half=False, carry=False, awake=True):
    """The bot as an RGBA image, with its marks in image coordinates: "feet" (its bottom centre),
    "grip" (carry pose: where the carried thing's bottom edge sits), "top" (its head's top
    centre) and, for the conductor at rest, "tip" (its baton). Sub-agents are half size."""
    c = Canvas(SCALE / 2 if half else SCALE, awake)
    ROLES[role](c, carry)
    cells = c.cells
    marks = {k: (math.floor(x * c.k), math.floor(y * c.k)) for k, (x, y) in c.marks.items()}
    x0, y0 = min(x for x, _ in cells), min(y for _, y in cells)
    w, h = max(x for x, _ in cells) - x0 + 1, max(y for _, y in cells) - y0 + 1
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    for (x, y), key in cells.items():
        colour = rgb(key)
        if not awake:
            colour = tuple(round(v + (d - v) * ASLEEP) for v, d in zip(colour, DARK))
        img.putpixel((x - x0, y - y0), colour + (255,))
    marks = {k: (x - x0, y - y0) for k, (x, y) in marks.items()}
    marks["feet"] = (w // 2, h)
    marks["top"] = (w // 2, min(y for (x, y) in cells if x == w // 2 + x0) - y0)
    return img, marks
