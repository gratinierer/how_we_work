# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "pillow==12.0.0",
#     "imageio-ffmpeg==0.6.0",
# ]
# ///
"""PROTOTYPE (story 2, ticket 02 spike) - throwaway, not production.

Renders storyboard scene S10 (review-code climax) as both cuts from one source:
  out/s10.mp4  detailed cut: typing animation, 30 fps, native x4 (1600x900), h264 yuv420p
  out/s10.gif  README cut: lines appear at once + blinking cursor, 10 fps, native x2 (800x450)

Run from the repo root:  uv run movie/proto-2-02/render.py
Frames are drawn at a native 400x225 canvas with Pillow (no antialiasing: pixel sprites
plus the Spleen 5x8 / 6x12 bitmap fonts), then integer-upscaled with nearest neighbour.
"""
import math
import pathlib
import sys
import tempfile
import time

import imageio_ffmpeg
from PIL import BdfFontFile, Image, ImageDraw, ImageFont

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import sprites as sp  # noqa: E402  (copied from the 01 mockup's HD sprite generator)

W, H = 400, 225
SPLIT = 200
CAP_H = 16
BG = (251, 250, 246)
TERM_BG = (43, 43, 58)
TERM_FG = (243, 238, 226)
TERM_DIM = (150, 150, 168)
INK = (43, 43, 58)
DOT = (122, 122, 138)
AXIS = {"Standards": (74, 144, 226), "Spec": (61, 187, 122), "Security": (243, 156, 52)}


# ---------- fonts ----------
def load_bdf(name):
    tmp = pathlib.Path(tempfile.mkdtemp())
    with open(HERE / "fonts" / f"{name}.bdf", "rb") as fp:
        BdfFontFile.BdfFontFile(fp).save(str(tmp / name))
    return ImageFont.load(str(tmp / f"{name}.pil"))


FONT = load_bdf("spleen-5x8")
CAPFONT = load_bdf("spleen-6x12")
CW, LH = 5, 9  # terminal cell width, line height


# ---------- sprites ----------
def sprite_img(builder, scale):
    grid, w, h, marks = builder().cropped()
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    px = img.load()
    for (x, y), k in grid.items():
        c = sp.color(k)
        px[x, y] = (int(c[1:3], 16), int(c[3:5], 16), int(c[5:7], 16), 255)
    img = img.resize((w * scale, h * scale), Image.NEAREST)
    return img, {k: (x * scale, y * scale) for k, (x, y) in marks.items()}


CONDUCTOR, CMARKS = sprite_img(sp.conductor, 2)
KIDS = [("Standards", sprite_img(sp.standards, 1)[0]),
        ("Spec", sprite_img(sp.spec, 1)[0]),
        ("Security", sprite_img(sp.police, 1)[0])]
C_POS = (262, 4)
TIP = (C_POS[0] + CMARKS["tip"][0], C_POS[1] + CMARKS["tip"][1])
KID_X = [228, 300, 372]  # centres
KID_BOTTOM = 160


# ---------- timelines (seconds) ----------
CUTS = {
    "video": dict(fps=30, scale=4, spawn=3, read=6, report=6, table=7, typing=True),
    "gif": dict(fps=10, scale=2, spawn=3, read=4, report=4, table=0, typing=False),
}


def ease(u):
    u = min(max(u, 0.0), 1.0)
    return u * u * (3 - 2 * u)


def lerp(a, b, u):
    return a + (b - a) * u


def dotted(d, a, b, upto=1.0, step=4):
    n = max(1, int(math.dist(a, b) // step))
    for i in range(int(n * upto) + 1):
        x, y = lerp(a[0], b[0], i / n), lerp(a[1], b[1], i / n)
        d.rectangle([round(x), round(y), round(x) + 1, round(y) + 1], fill=DOT)


def card(d, x, y, col, big=False):
    w, h = (34, 24) if big else (9, 11)
    d.rectangle([x, y, x + w, y + h], fill=INK)
    d.rectangle([x + 1, y + 1, x + w - 1, y + h - 1], fill=(255, 255, 255))
    if big:
        for i, c in enumerate(AXIS.values()):
            d.rectangle([x + 3, y + 4 + i * 6, x + 6, y + 7 + i * 6], fill=c)
            d.rectangle([x + 9, y + 5 + i * 6, x + 30, y + 6 + i * 6], fill=(200, 200, 210))
    else:
        d.rectangle([x + 2, y + 2, x + 6, y + 3], fill=col)
        d.rectangle([x + 2, y + 6, x + 6, y + 6], fill=(200, 200, 210))
        d.rectangle([x + 2, y + 8, x + 5, y + 8], fill=(200, 200, 210))


# terminal script: (start-second-key, text, typed-by-human)
def term_lines(c):
    s, r, p = c["spawn"], c["read"], c["report"]
    rows = [
        (0.0, "sfa $ /review-code since main", True),
        (0.9, "4 commits since main", False),
        (1.3, "spawning 3 reviewers in parallel", False),
        (s + 0.2, "  Standards  reading the diff ...", False),
        (s + 0.5, "  Spec       reading the diff ...", False),
        (s + 0.8, "  Security   reading the diff ...", False),
        (s + r + p - 1.2, "", False),
        (s + r + p - 1.2, "  Axis       Findings", False),
        (s + r + p - 1.0, "  Standards  1", False),
        (s + r + p - 0.8, "  Spec       0", False),
        (s + r + p - 0.6, "  Security   0", False),
        (s + r + p - 0.2, "wrote .stories/2-.../code-review.md", False),
    ]
    return rows


def draw_terminal(d, t, c):
    d.rectangle([0, 0, SPLIT - 1, H - CAP_H - 1], fill=TERM_BG)
    d.rectangle([0, 0, SPLIT - 1, 8], fill=(60, 60, 78))
    for i, col in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        d.rectangle([4 + i * 6, 3, 6 + i * 6, 5], fill=col)
    y = 12
    cursor = None
    for start, text, human in term_lines(c):
        if t < start:
            break
        shown = text
        if c["typing"]:
            rate = 14 if human else 60  # chars per second
            shown = text[: int((t - start) * rate)]
        colour = TERM_FG if human or not text.startswith("  ") else TERM_DIM
        for key, col in AXIS.items():
            if text.startswith("  " + key):
                d.rectangle([4, y + 2, 6, y + 5], fill=col)
        d.text((4, y), shown, font=FONT, fill=colour)
        cursor = (4 + len(shown) * CW, y)
        y += LH
    if cursor and int(t * 2) % 2 == 0:
        d.rectangle([cursor[0] + 1, cursor[1], cursor[0] + CW - 1, cursor[1] + 7], fill=TERM_FG)


def draw_workshop(img, d, t, c):
    s, r, p = c["spawn"], c["read"], c["report"]
    d.rectangle([SPLIT, 0, W - 1, H - CAP_H - 1], fill=BG)
    d.rectangle([SPLIT, H - CAP_H - 18, W - 1, H - CAP_H - 1], fill=(239, 233, 220))  # floor
    for i, (name, kid) in enumerate(KIDS):  # spawn lines first, behind the conductor
        ui = ease((t - i * 0.4) / (s - 0.8))
        if ui > 0:
            dotted(d, TIP, (KID_X[i], KID_BOTTOM - kid.height - 3), upto=min(1, ui * 1.3))
    img.alpha_composite(CONDUCTOR, C_POS)
    for i, (name, kid) in enumerate(KIDS):
        ui = ease((t - i * 0.4) / (s - 0.8))
        if ui <= 0:
            continue
        target = (KID_X[i], KID_BOTTOM - kid.height)
        cx = lerp(TIP[0], target[0], ui)
        cy = lerp(TIP[1], target[1], ui)
        bob = 0
        if s <= t < s + r:  # reading: bob, out of phase
            bob = -1 if int(t * 4 + i) % 2 else 0
        img.alpha_composite(kid, (round(cx - kid.width / 2), round(cy) + bob))
        if ui >= 1:
            d.text((KID_X[i] - len(name) * 5 // 2, KID_BOTTOM + 3), name, font=FONT, fill=AXIS[name])
        if s <= t < s + r:  # thinking dots
            n = int(t * 3 + i) % 4
            for k in range(n):
                d.rectangle([KID_X[i] + 10 + k * 3, target[1] - 6, KID_X[i] + 11 + k * 3, target[1] - 5], fill=DOT)
        # report card flies back to the conductor
        tr = (t - s - r - i * 0.5) / (p - 2.0)
        if 0 < tr:
            fu = ease(tr)
            sx, sy = KID_X[i], target[1] - 14
            ex, ey = C_POS[0] - 20, 70
            x = lerp(sx, ex, fu)
            y = lerp(sy, ey, fu) - math.sin(fu * math.pi) * 25
            if fu < 1:
                card(d, round(x), round(y), AXIS[name])
    if t >= s:  # the diff page they all read
        pu = ease((t - s) / 0.6)
        x0, y0 = 286, round(lerp(96, 92, pu))
        d.rectangle([x0, y0, x0 + 26, y0 + 20], fill=INK)
        d.rectangle([x0 + 1, y0 + 1, x0 + 25, y0 + 19], fill=(255, 250, 240))
        for k in range(5):
            col = (61, 187, 122) if k % 2 == 0 else (229, 127, 168)
            d.rectangle([x0 + 3, y0 + 3 + k * 3, x0 + 3 + (6, 18, 12, 20, 9)[k], y0 + 4 + k * 3], fill=col)
    if t >= s + r + p - 1.4:  # merged report card + the file it writes
        card(d, C_POS[0] - 40, 60, None, big=True)
        d.text((SPLIT + 6, H - CAP_H - 13), "## code-review.md", font=FONT, fill=INK)


def caption(d, text):
    d.rectangle([0, H - CAP_H, W - 1, H - 1], fill=(239, 233, 220))
    d.text(((W - len(text) * 6) // 2, H - CAP_H + 2), text, font=CAPFONT, fill=INK)


def frame(t, c):
    img = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(img)
    draw_terminal(d, t, c)
    draw_workshop(img, d, t, c)
    caption(d, "The climax: three reviewers at once: standards, spec, security.")
    return img.convert("RGB")


def render(cut, out):
    c = CUTS[cut]
    dur = c["spawn"] + c["read"] + c["report"] + c["table"]
    n = round(dur * c["fps"])
    frames = [frame(i / c["fps"], c) for i in range(n)]
    size = (W * c["scale"], H * c["scale"])
    if cut == "gif":
        # Every colour is exact (no antialiasing), so one shared palette, no dithering.
        colours = sorted({col for f in frames for _, col in f.getcolors(256 * 256)})
        assert len(colours) <= 256, len(colours)
        pal = Image.new("P", (1, 1))
        pal.putpalette([v for col in colours for v in col] + [0] * (768 - 3 * len(colours)))
        pframes = [f.quantize(palette=pal, dither=Image.Dither.NONE).resize(size, Image.NEAREST) for f in frames]
        pframes[0].save(out, save_all=True, append_images=pframes[1:], duration=1000 // c["fps"],
                        loop=0, optimize=False, disposal=1)
        print(f"  gif colours: {len(colours)}")
    else:
        w = imageio_ffmpeg.write_frames(str(out), size, fps=c["fps"], codec="libx264",
                                        pix_fmt_out="yuv420p", macro_block_size=1,
                                        output_params=["-crf", "20", "-preset", "slow", "-tune", "animation"])
        w.send(None)
        for f in frames:
            w.send(f.resize(size, Image.NEAREST).tobytes())
        w.close()
    return dur, frames


def main():
    outdir = HERE / "out"
    outdir.mkdir(exist_ok=True)
    print(f"ffmpeg: {imageio_ffmpeg.get_ffmpeg_version()} ({imageio_ffmpeg.get_ffmpeg_exe()})")
    for cut, name in (("video", "s10.mp4"), ("gif", "s10.gif")):
        t0 = time.perf_counter()
        dur, frames = render(cut, outdir / name)
        el = time.perf_counter() - t0
        kb = (outdir / name).stat().st_size / 1024
        print(f"{name}: {dur:.0f} s, {len(frames)} frames, {kb:.0f} KB ({kb / dur:.0f} KB/s), render {el:.1f} s")
        if cut == "gif":  # stills for a legibility check, at GIF scale
            for sec in (1.5, 6.0, 10.5):
                f = frames[int(sec * CUTS["gif"]["fps"])].resize((W * 2, H * 2), Image.NEAREST)
                f.save(outdir / f"still-{sec:04.1f}s.png")


if __name__ == "__main__":
    main()
