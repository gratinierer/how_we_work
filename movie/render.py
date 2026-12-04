#!/usr/bin/env -S uv run --locked --no-python-downloads --script
# /// script
# requires-python = "==3.14.*"
# dependencies = [
#     "pillow==12.0.0",
#     "imageio-ffmpeg==0.6.0",
# ]
# ///
"""Render the movie "How this repo is built" from the scene file and the values file.

Run from the repo root:
  uv run --locked --no-python-downloads movie/render.py                  # full: out/movie.mp4 + out/movie.gif
  uv run --locked --no-python-downloads movie/render.py --preview        # out/preview.gif, native size
  uv run --locked --no-python-downloads movie/render.py --contact-sheet  # out/contact-sheet.png
  ... --scene S10 [--scene S0a]                                           # only the named scenes, any mode

Every frame is drawn on the native 216x270 canvas (workshop on top, caption band, terminal
below) with Pillow, no antialiasing, in the Spleen bitmap fonts, then integer-upscaled.
Before anything is written, the scrub check refuses any string to be drawn that holds a
forbidden value; it reads the username and the origin remote from git for that alone.
"""
import argparse
import hashlib
import math
import pathlib
import re
import subprocess
import sys
import tempfile
import textwrap
import tomllib

import imageio_ffmpeg
from PIL import BdfFontFile, Image, ImageDraw, ImageFont

HERE = pathlib.Path(__file__).resolve().parent

W, H = 216, 270
WORKSHOP_H, BAND_H, TERM_H = 140, 26, 104
BAND_Y = WORKSHOP_H
TERM_Y = WORKSHOP_H + BAND_H
CW, LH = 5, 8  # cell width and line height of the 5x8 font
COLS = W // CW  # 43
WORKSHOP_ROWS, TERM_ROWS = (WORKSHOP_H - 2) // LH, TERM_H // LH  # 17, 13
CAP_COLS, CAP_ROWS = W // 6, 2  # 36 columns of the 6x12 font, two lines

BG = (251, 250, 246)
BAND = (239, 233, 220)
INK = (43, 43, 58)
DOT = (122, 122, 138)
TERM_BG = (43, 43, 58)
TERM_FG = (243, 238, 226)
TERM_DIM = (150, 150, 168)
WHITE = (255, 255, 255)
BOTS = {  # storyboard token: (label, box colour)
    "[o_o]": ("main", (139, 124, 246)),
    "(o_o)": ("sub", (122, 122, 138)),
    "(R)": ("R", (74, 144, 226)),
    "(I)": ("I", (242, 201, 76)),
    "(M)": ("M", (229, 127, 168)),
}
BOT_RE = re.compile("|".join(re.escape(token) for token in BOTS))
VALUE_RE = re.compile(r"\{([A-Za-z0-9_.]+)\}")

MODES = {  # fps, upscale, durations and captions used, typing animation
    "video": dict(fps=30, scale=5, cut="video", typing=True),
    "gif": dict(fps=10, scale=3, cut="gif", typing=False),
    "preview": dict(fps=10, scale=1, cut="video", typing=False),
}


# ---------- fonts ----------
def load_bdf(name):
    with tempfile.TemporaryDirectory() as tmp:
        with open(HERE / "fonts" / f"{name}.bdf", "rb") as fp:
            BdfFontFile.BdfFontFile(fp).save(f"{tmp}/{name}")
        return ImageFont.load(f"{tmp}/{name}.pil")


FONT = load_bdf("spleen-5x8")
CAPFONT = load_bdf("spleen-6x12")


# ---------- the scene file and the values file ----------
def flatten(table, prefix=""):
    out = {}
    for key, value in table.items():
        if isinstance(value, dict):
            out |= flatten(value, f"{prefix}{key}.")
        else:
            out[f"{prefix}{key}"] = value
    return out


def load_values(path):
    data = tomllib.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    for group, table in data.items():
        if table.get("source") not in ("plan", "logs") or "as_of" not in table:
            raise SystemExit(f"{path}: [{group}] needs source = \"plan\" or \"logs\" and an as_of date")
    return flatten(data)


def fill(text, scene, values):
    """Put the scene's listed values into its text; a value it doesn't list is an error."""
    def value(match):
        key = match.group(1)
        if key not in scene["values"]:
            raise SystemExit(f"scene {scene['id']}: uses {{{key}}} but does not list it in values")
        if key not in values:
            raise SystemExit(f"scene {scene['id']}: value {key} is not in the values file")
        return str(values[key])
    return VALUE_RE.sub(value, text)


def text_block(scene, field, rows, values):
    lines = fill(scene.get(field, ""), scene, values).rstrip("\n").splitlines()
    if len(lines) > rows or any(len(line) > COLS for line in lines):
        raise SystemExit(f"scene {scene['id']}: {field} must fit {rows} lines of {COLS} columns")
    return lines


def caption_lines(scene, field, values):
    lines = textwrap.wrap(fill(scene.get(field, ""), scene, values), CAP_COLS)
    if len(lines) > CAP_ROWS:
        raise SystemExit(f"scene {scene['id']}: {field} must fit {CAP_ROWS} lines of {CAP_COLS} columns")
    return lines


def load_scenes(path, values, only):
    scenes = tomllib.loads(pathlib.Path(path).read_text(encoding="utf-8")).get("scene", [])
    ids = [s["id"] for s in scenes]
    for name in only or []:
        if name not in ids:
            raise SystemExit(f"--scene {name}: no such scene in {path}")
    out = []
    for s in scenes:
        if s.get("frame") != "animatic":
            raise SystemExit(f"scene {s['id']}: unknown frame {s.get('frame')!r}")
        if not (isinstance(s["video"], (int, float)) and s["video"] > 0):
            raise SystemExit(f"scene {s['id']}: video must be a duration in seconds")
        if s["gif"] != "dropped" and not (isinstance(s["gif"], (int, float)) and s["gif"] > 0):
            raise SystemExit(f"scene {s['id']}: gif must be a duration in seconds or \"dropped\"")
        s.setdefault("values", [])
        beats = [fill(b, s, values) for b in s.get("beats", [])]
        if any(len(b) + 4 > COLS for b in beats):
            raise SystemExit(f"scene {s['id']}: a beat must fit {COLS - 4} columns")
        out.append(dict(
            id=s["id"], video=s["video"], gif=s["gif"], beats=beats,
            workshop=text_block(s, "workshop", WORKSHOP_ROWS, values),
            terminal=text_block(s, "terminal", TERM_ROWS, values),
            caption={"video": caption_lines(s, "caption", values),
                     "gif": caption_lines(s, "gif_caption" if "gif_caption" in s else "caption", values)},
        ))
    return [s for s in out if not only or s["id"] in only]


# ---------- the scrub check (security rules 3-5) ----------
END_CARD = "S12"  # the video's end card: the only place the repo URL and contact address may show
# The contact address, kept as a hash so the code itself doesn't carry it (rule 3).
CONTACT_SHA256 = "f74bf7376f20a95cd236edfad0189639bb483495c48fead744ed3714c366988c"
DATE = r"(?<!\d)\d{4}-\d{2}-\d{2}"
TIME = r"(?<!\d)\d{1,2}:\d{2}(?!\d)"
# shortcut: hostnames are caught by a list of common TLDs; a bare machine name (no dot) or a
# rarer TLD passes. Upgrade to a full TLD list if a values or scene edit ever needs one.
TLDS = "com|org|net|io|dev|ai|app|edu|gov|co|uk|de|info|biz|me|cloud|local|internal|lan"
FORBIDDEN = {  # class: pattern, matched ignoring case
    "email": r"[\w.+-]+@[\w-]+(\.[\w-]+)+",
    "account ID or ARN": r"\b\d{12}\b|\barn:",
    "hostname or URL": rf"\b[a-z][a-z0-9+.-]*://|\bwww\.|\blocalhost\b|\b\d{{1,3}}(\.\d{{1,3}}){{3}}\b"
                       rf"|\b[a-z0-9-]+(\.[a-z0-9-]+)*\.({TLDS})\b",
    "absolute path": r"(?<![\w.])/[\w.-]+/|(?<![\w.])/(home|workspaces|Users|root|tmp)\b|(?<!\w)~/|\b[a-z]:\\",
    "commit hash": r"\b(?=[0-9a-f]*\d)(?=[0-9a-f]*[a-f])[0-9a-f]{7,40}\b",
    "finding text": r"\b[RC]\d+\b|co-authored-by:|assisted-by:|failed test:",
    "timestamp": rf"{DATE}|{TIME}",
}
END_CARD_TIMESTAMP = TIME  # the end card's "numbers as of <date>" may show the date


def git(*args):
    done = subprocess.run(["git", *args], capture_output=True, text=True, cwd=HERE)
    return done.stdout.strip() if done.returncode == 0 else ""


def repo_url(remote):
    """A remote's URL as https://host/owner/repo and its owner; ("", "") if it isn't one."""
    m = re.fullmatch(r"(?:[a-z+]+://)?(?:[^@/]+@)?([^/:]+)[/:]([^/]+)/([^/]+?)(?:\.git)?/?", remote)
    return (f"https://{m[1]}/{m[2]}/{m[3]}", m[2]) if m else ("", "")


def identity(path):
    """The username and the origin remote: read from git here, and only here (rule 5)."""
    if path:  # the tests' fixture stands in for git
        return tomllib.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    return {"username": git("config", "user.name"), "origin": git("remote", "get-url", "origin")}


def drawn(scene, cut):
    """Every string the scene draws in this cut, by field. Text drawn from code (a card) goes here too."""
    yield "id", scene["id"]
    for field in ("workshop", "terminal", "beats"):
        yield field, "\n".join(scene[field])
    yield "caption" if cut == "video" else "gif_caption", "\n".join(scene["caption"][cut])


def scrub(scenes, modes, values, ident):
    """Fail, before anything is written, if any string to be drawn holds a forbidden value."""
    problems, forbidden = [], dict(FORBIDDEN)
    url, owner = repo_url(ident.get("origin", ""))
    for kind, name, source in (("username", ident.get("username", ""), "the username (git config user.name)"),
                               ("GitHub owner", owner, "the GitHub owner (the origin remote)")):
        if name.strip():
            forbidden[kind] = r"(?<!\w)" + r"\s+".join(map(re.escape, name.split())) + r"(?!\w)"
        else:
            problems.append(f"scrub: cannot read {source}, so it can't be checked")
    exempt = [v for k, v in values.items()
              if (k == "end_card.repo_url" and url and repo_url(str(v))[0] == url)
              or (k == "end_card.contact" and hashlib.sha256(str(v).encode()).hexdigest() == CONTACT_SHA256)]
    for cut in {MODES[mode]["cut"] for mode in modes}:
        for scene in scenes:
            if scene[cut] == "dropped":
                continue
            end_card = cut == "video" and scene["id"] == END_CARD
            for field, text in drawn(scene, cut):
                if end_card:
                    for allowed in exempt:
                        text = text.replace(allowed, " ")
                for kind, pattern in forbidden.items():
                    if end_card and kind == "timestamp":
                        pattern = END_CARD_TIMESTAMP
                    problem = f"scrub: scene {scene['id']} {field}: {kind}"
                    if re.search(pattern, text, re.IGNORECASE) and problem not in problems:
                        problems.append(problem)
    if problems:
        raise SystemExit("\n".join(problems + ["scrub check failed: nothing was written"]))


# ---------- drawing ----------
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


def draw_workshop(d, scene, t, dur):
    d.rectangle([0, 0, W - 1, WORKSHOP_H - 1], fill=BG)
    d.text((W - 1 - len(scene["id"]) * CW, 1), scene["id"], font=FONT, fill=DOT)
    bots = []
    for row, line in enumerate(scene["workshop"]):
        y = 2 + row * LH
        d.text((1, y), BOT_RE.sub(lambda m: " " * len(m.group()), line), font=FONT, fill=INK)
        bots += [(m.group(), 1 + m.start() * CW, y) for m in BOT_RE.finditer(line)]
    # Placeholder bots: labelled boxes that appear one after another; sub-agents slide out
    # of the first main bot on a dotted line.
    home = next(((x, y) for token, x, y in bots if token == "[o_o]"), None)
    gap = min(0.4, 0.5 * dur / max(len(bots), 1))
    for k, (token, x, y) in enumerate(bots):
        u = (t - k * gap) / 0.6
        if u < 0:
            continue
        if home and token != "[o_o]":
            dotted(d, home, (x, y), upto=ease(u))
            x, y = round(lerp(home[0], x, ease(u))), round(lerp(home[1], y, ease(u)))
        label, colour = BOTS[token]
        w = len(token) * CW
        d.rectangle([x, y - 1, x + w - 1, y + LH], fill=colour, outline=INK)
        d.text((x + (w - len(label) * CW) // 2, y), label, font=FONT, fill=WHITE)
    if scene["beats"]:  # in-between beats: captioned placeholders, one after another
        beat = scene["beats"][min(int(t / dur * len(scene["beats"])), len(scene["beats"]) - 1)]
        text = f"~ {beat} ~"
        x, y = W - 2 - len(text) * CW, WORKSHOP_H - LH - 2
        d.rectangle([x - 2, y - 1, W - 1, WORKSHOP_H - 1], fill=BAND)
        d.text((x, y), text, font=FONT, fill=DOT)


def draw_band(d, lines):
    d.rectangle([0, BAND_Y, W - 1, TERM_Y - 1], fill=BAND)
    for i, line in enumerate(lines):
        d.text(((W - len(line) * 6) // 2, BAND_Y + 1 + i * 12), line, font=CAPFONT, fill=INK)


def draw_terminal(d, scene, t, dur, typing):
    d.rectangle([0, TERM_Y, W - 1, H - 1], fill=TERM_BG)
    lines = scene["terminal"]
    step = 0.6 * dur / max(len(lines), 1)
    cursor = (1, TERM_Y)
    for i, line in enumerate(lines):
        start = i * step
        if t < start:
            break
        human = line.startswith(("> ", "$ "))
        shown = line[: 2 + int((t - start) * 14)] if typing and human else line
        y = TERM_Y + i * LH
        d.text((1, y), shown, font=FONT, fill=TERM_FG if human else TERM_DIM)
        cursor = (1 + len(shown) * CW, y)
    if int(t * 2) % 2 == 0 and cursor[0] + CW <= W:
        d.rectangle([cursor[0], cursor[1], cursor[0] + CW - 2, cursor[1] + LH - 1], fill=TERM_FG)


def frame(scene, t, mode):
    m = MODES[mode]
    dur = scene[m["cut"]]
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    draw_workshop(d, scene, t, dur)
    draw_band(d, scene["caption"][m["cut"]])
    draw_terminal(d, scene, t, dur, m["typing"])
    return img


def frames(scenes, mode):
    m = MODES[mode]
    for scene in scenes:
        dur = scene[m["cut"]]
        if dur == "dropped":
            continue
        for i in range(round(dur * m["fps"])):
            yield frame(scene, i / m["fps"], mode)


# ---------- outputs ----------
def write_gif(scenes, mode, out):
    m = MODES[mode]
    runs = []  # [native frame, frame count]: identical frames in a row are stored once
    for f in frames(scenes, mode):
        if runs and runs[-1][0].tobytes() == f.tobytes():
            runs[-1][1] += 1
        else:
            runs.append([f, 1])
    # Every colour is exact (no antialiasing), so one shared palette, no dithering.
    colours = sorted({c for f, _ in runs for _, c in f.getcolors(W * H)})
    pal = Image.new("P", (1, 1))
    pal.putpalette([v for c in colours for v in c] + [0] * (768 - 3 * len(colours)))
    size = (W * m["scale"], H * m["scale"])
    pframes = [f.quantize(palette=pal, dither=Image.Dither.NONE).resize(size, Image.NEAREST) for f, _ in runs]
    pframes[0].save(out, save_all=True, append_images=pframes[1:], loop=0, optimize=False, disposal=1,
                    duration=[n * 1000 // m["fps"] for _, n in runs])


def write_mp4(scenes, out):
    m = MODES["video"]
    size = (W * m["scale"], H * m["scale"])
    w = imageio_ffmpeg.write_frames(str(out), size, fps=m["fps"], codec="libx264", pix_fmt_out="yuv420p",
                                    macro_block_size=1, ffmpeg_log_level="error",
                                    output_params=["-crf", "20", "-preset", "slow", "-tune", "animation"])
    w.send(None)
    for f in frames(scenes, "video"):
        w.send(f.resize(size, Image.NEAREST).tobytes())
    w.close()


def write_contact_sheet(scenes, out):
    fps = MODES["preview"]["fps"]
    cols = min(len(scenes), 7)
    sheet = Image.new("RGB", (cols * W, math.ceil(len(scenes) / cols) * H), BG)
    for k, scene in enumerate(scenes):  # each scene's last preview frame, in scene-file order
        still = frame(scene, (round(scene["video"] * fps) - 1) / fps, "preview")
        sheet.paste(still, ((k % cols) * W, (k // cols) * H))
    sheet.save(out)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--scenes", default=HERE / "scenes.toml", help="the scene file")
    p.add_argument("--values", default=HERE / "values.toml", help="the values file")
    p.add_argument("--out", default=HERE / "out", help="output folder")
    p.add_argument("--scrub-identity", metavar="FILE",
                   help="tests only: a TOML file with username and origin, read instead of git")
    p.add_argument("--scene", action="append", metavar="ID", help="render only this scene (repeatable)")
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--preview", action="store_true", help="native 216x270 GIF at 10 fps")
    mode.add_argument("--contact-sheet", action="store_true", help="one still per scene, one PNG")
    args = p.parse_args()

    values = load_values(args.values)
    scenes = load_scenes(args.scenes, values, args.scene)
    if not scenes:
        raise SystemExit(f"{args.scenes}: no scenes")
    modes = ["preview"] if args.preview or args.contact_sheet else ["video", "gif"]
    scrub(scenes, modes, values, identity(args.scrub_identity))
    out = pathlib.Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    if args.preview:
        write_gif(scenes, "preview", out / "preview.gif")
    elif args.contact_sheet:
        write_contact_sheet(scenes, out / "contact-sheet.png")
    else:
        write_mp4(scenes, out / "movie.mp4")
        if any(s["gif"] != "dropped" for s in scenes):
            write_gif(scenes, "gif", out / "movie.gif")
        else:
            print("render: every selected scene is dropped from the GIF cut; movie.gif not written",
                  file=sys.stderr)


if __name__ == "__main__":
    main()
