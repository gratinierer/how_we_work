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
  uv run --locked --no-python-downloads movie/render.py                  # full: out/movie.mp4
  uv run --locked --no-python-downloads movie/render.py --preview        # out/preview.gif, native size
  uv run --locked --no-python-downloads movie/render.py --contact-sheet  # out/contact-sheet.png
  ... --scene S10 [--scene S0a]                                           # only the named scenes, any mode

Every frame is drawn on the native 216x270 canvas (workshop on top, caption band, terminal
below) with Pillow, no antialiasing, in the Spleen bitmap fonts, then integer-upscaled.
The film is one take on one stage: each scene states its end state (cast and props), and
its start animates the change from the previous scene's end state; nothing cuts.
Before anything is written, the scrub check refuses any string to be drawn that holds a
forbidden value; it reads the username and the origin remote from git for that alone.
"""
import argparse
import hashlib
import math
import pathlib
import re
import subprocess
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
TERM_ROWS = TERM_H // LH  # 13
CAP_COLS, CAP_ROWS = W // 6, 2  # 36 columns of the 6x12 font, two lines
# The one set: the conductor's spot, the sub-agents' two rows, the props' shelf rows.
HOME, CAST_Y, SET_Y, SET_ROWS = ((W - 24) // 2, 16), 40, 68, 6
CHIP_DY = LH + 3  # a carried prop hangs just below its bot

BG = (251, 250, 246)
BAND = (239, 233, 220)
INK = (43, 43, 58)
DOT = (122, 122, 138)
TERM_BG = (43, 43, 58)
TERM_FG = (243, 238, 226)
TERM_DIM = (150, 150, 168)
WHITE = (255, 255, 255)
BOTS = {  # cast role: box colour
    "main": (139, 124, 246),
    "sub": (122, 122, 138),
    "R": (74, 144, 226),
    "I": (242, 201, 76),
    "M": (229, 127, 168),
}
VALUE_RE = re.compile(r"\{([A-Za-z0-9_.]+)\}")

MODES = {  # fps, upscale, typing animation
    "video": dict(fps=30, scale=5, typing=True),
    "preview": dict(fps=10, scale=1, typing=False),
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


def box_w(label):
    return max(len(label), 3) * CW + 4


def flow(labels, top, rows, row_h, gap, what, scene_id, centred):
    """Slots for labelled boxes, left to right in rows from y = top: [(x, y)], in order."""
    lines = [[]]
    for label in labels:
        if lines[-1] and sum(box_w(x) + gap for x in lines[-1]) + box_w(label) > W - 4:
            lines.append([])
        lines[-1].append(label)
    if len(lines) > rows:
        raise SystemExit(f"scene {scene_id}: {what} must fit {rows} rows of {W - 4} px")
    slots = []
    for r, line in enumerate(lines):
        x = (W - sum(box_w(x) for x in line) - gap * (len(line) - 1)) // 2 if centred else 2
        for label in line:
            slots.append((x, top + r * row_h))
            x += box_w(label) + gap
    return slots


def end_state(s, values):
    """The scene's cast (sub-agents, as role:label) and props, with their slots on the set."""
    cast, props = [fill(c, s, values) for c in s.get("cast", [])], [fill(p, s, values) for p in s.get("props", [])]
    for what, names in (("cast", cast), ("props", props)):
        if len(set(names)) < len(names):
            raise SystemExit(f"scene {s['id']}: {what} names must be unique")
    for c in cast:
        role, _, label = c.partition(":")
        if role not in BOTS or role == "main" or not label:
            raise SystemExit(f"scene {s['id']}: cast {c!r} must be role:label, role one of "
                             f"{', '.join(r for r in BOTS if r != 'main')} (the conductor is always on stage)")
    return dict(cast=dict(zip(cast, flow([c.partition(":")[2] for c in cast], CAST_Y, 2, 14, 6, "cast", s["id"], True))),
                # the shelf fills from the left, so a new prop leaves the others where they stand
                props=dict(zip(props, flow(props, SET_Y, SET_ROWS, 11, 3, "props", s["id"], False))))


def load_scenes(path, values, only):
    scenes = tomllib.loads(pathlib.Path(path).read_text(encoding="utf-8")).get("scene", [])
    ids = [s["id"] for s in scenes]
    for name in only or []:
        if name not in ids:
            raise SystemExit(f"--scene {name}: no such scene in {path}")
    out = []
    for s in scenes:
        if not (isinstance(s["video"], (int, float)) and s["video"] > 0):
            raise SystemExit(f"scene {s['id']}: video must be a duration in seconds")
        s.setdefault("values", [])
        beats = [fill(b, s, values) for b in s.get("beats", [])]
        if any(len(b) + 4 > COLS - 5 for b in beats):  # left of the scene id, on the top line
            raise SystemExit(f"scene {s['id']}: a beat must fit {COLS - 9} columns")
        out.append(dict(id=s["id"], video=s["video"], beats=beats, caption=caption_lines(s, "caption", values),
                        terminal=text_block(s, "terminal", TERM_ROWS, values), **end_state(s, values)))
    return [s for s in out if not only or s["id"] in only]


# ---------- the scrub check (security rules 3-5) ----------
END_CARD = "S12"  # the end card: the only place the repo URL and contact address may show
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


def drawn(scene):
    """Every string the scene draws, by field. Text drawn from code (a card) goes here too."""
    yield "id", scene["id"]
    for field in ("cast", "props", "terminal", "beats", "caption"):
        yield field, "\n".join(scene[field])
    yield "terminal", "\n".join(chip for _, chip in typed(scene["terminal"]))


def scrub(scenes, values, ident):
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
    for scene in scenes:
        end_card = scene["id"] == END_CARD
        for field, text in drawn(scene):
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


# ---------- the stage: who moves where, carrying what ----------
def typed(lines):
    """What the human types, by terminal line: (line index, the chip a bot carries from the terminal)."""
    return [(i, line[2:].strip()[:12]) for i, line in enumerate(lines) if line.startswith(("> ", "$ "))]


def line_start(i, n, dur):
    """When the scene's terminal line i starts: one step in, so the boundary frame scrolls nothing."""
    return (i + 1) * 0.6 * dur / (n + 1)


def wing(slot, label):
    """The nearer wing, just off the frame edge, at the slot's height."""
    return (-box_w(label) - 1, slot[1]) if slot[0] + box_w(label) // 2 < W // 2 else (W + 1, slot[1])


def above(slot):
    return slot[0], slot[1] - CHIP_DY


def plan(scene, prev):
    """The change from prev's end state to the scene's, at the scene's start.

    Sub-agents walk in from the wings, off to them, or to a new spot. Every prop is carried by
    a bot: a new one by a sub-agent on stage (in turn) or else the conductor, which also
    carries props off the set or to a new spot, and fetches each line the human types.
    Returns each bot's start and moves [(t0, t1, from, to, chip)] and each prop's shelf
    spans [(label, slot, shown from, shown until)].
    """
    dur, inf = scene["video"], math.inf
    walk = min(1.2, 0.25 * dur)
    label = {c: c.partition(":")[2] for c in [*prev["cast"], *scene["cast"]]} | {"main": "main"}
    # a job: (earliest, its legs [(to, chip)], marks [(shelf entry, field, leg, 0 its start | 1 its end)])
    start, jobs = {"main": HOME}, {"main": []}
    for c in label:
        if c == "main":
            continue
        a = prev["cast"].get(c) or wing(scene["cast"][c], label[c])
        b = scene["cast"].get(c) or wing(prev["cast"][c], label[c])
        start[c], jobs[c] = a, [(0, [(b, None)], [])]
    home = lambda bot: scene["cast"].get(bot, HOME)
    shelf, subs = [], list(scene["cast"])
    for prop, old in prev["props"].items():
        new = scene["props"].get(prop)
        if new == old:
            shelf.append([prop, old, 0, inf])
            continue
        gone = [prop, old, 0, None]  # off the shelf as the conductor picks it up
        dest = above(new) if new else (W - box_w("main"), above(old)[1])  # to a new spot, or the wing
        legs, marks = [(above(old), None), (dest, prop), (HOME, None)], [(gone, 3, 1, 0)]
        if new:
            moved = [prop, new, None, inf]
            marks.append((moved, 2, 1, 1))
            shelf.append(moved)
        shelf.append(gone)
        jobs["main"].append((walk, legs, marks))
    for k, prop in enumerate(p for p in scene["props"] if p not in prev["props"]):
        bot = subs[k % len(subs)] if subs else "main"
        put = [prop, scene["props"][prop], None, inf]
        shelf.append(put)
        jobs[bot].append((walk, [(above(put[1]), prop), (home(bot), None)], [(put, 2, 0, 1)]))
    n = len(scene["terminal"])
    for i, chip in typed(scene["terminal"]):
        ready = line_start(i, n, dur) + len(scene["terminal"][i]) / 14
        jobs["main"].append((ready, [((HOME[0], WORKSHOP_H - CHIP_DY - LH), None), (HOME, "> " + chip)], []))
    legs = max(sum(len(j[1]) for j in js if j[0] > 0) for js in jobs.values())
    leg = min(0.6, (0.9 * dur - walk) / max(legs, 1))
    moves = {}
    for bot, js in jobs.items():
        t, pos, moves[bot] = 0.0, start[bot], []
        for earliest, path, marks in sorted(js, key=lambda j: j[0]):
            t = max(t, earliest)
            first = len(moves[bot])
            for to, chip in path:
                span = walk if earliest == 0 else leg
                moves[bot].append([t, t + span, pos, to, chip])
                t, pos = t + span, to
            for entry, field, i, end in marks:
                entry[field] = moves[bot][first + i][end]
    end = max([m[1] for ms in moves.values() for m in ms] + [0])
    last = min(0.95 * dur, dur - 0.15)  # the end state stands by the last frame, at 10 fps too
    if end > last:  # a crowded scene: everything faster
        squeeze = last / end
        for m in (m for ms in moves.values() for m in ms):
            m[0], m[1] = m[0] * squeeze, m[1] * squeeze
        for entry in shelf:
            entry[2], entry[3] = entry[2] * squeeze, entry[3] * squeeze
    return dict(start=start, moves=moves, label=label, shelf=shelf)


def where(take, bot, t):
    """The bot's spot at time t and the chip in its hands, if any."""
    pos = take["plan"]["start"][bot]
    for t0, t1, a, b, chip in take["plan"]["moves"][bot]:
        if t < t0:
            break
        if t < t1:
            u = ease((t - t0) / (t1 - t0))
            return (round(lerp(a[0], b[0], u)), round(lerp(a[1], b[1], u))), chip
        pos = b
    return pos, None


# ---------- drawing ----------
def ease(u):
    u = min(max(u, 0.0), 1.0)
    return u * u * (3 - 2 * u)


def lerp(a, b, u):
    return a + (b - a) * u


def dotted(d, a, b, step=4):
    n = max(1, int(math.dist(a, b) // step))
    for i in range(n + 1):
        x, y = lerp(a[0], b[0], i / n), lerp(a[1], b[1], i / n)
        d.rectangle([round(x), round(y), round(x) + 1, round(y) + 1], fill=DOT)


def box(d, pos, label, fill, ink, outline=INK):
    x, y = pos
    w = box_w(label)
    d.rectangle([x, y - 1, x + w - 1, y + LH], fill=fill, outline=outline)
    d.text((x + (w - len(label) * CW) // 2, y), label, font=FONT, fill=ink)


def chip(d, pos, label):
    """A carried prop, or what the human typed (terminal colours)."""
    typed_in = label.startswith("> ")
    box(d, (pos[0], pos[1] + CHIP_DY), label, TERM_BG if typed_in else WHITE, TERM_FG if typed_in else INK, DOT)


def draw_workshop(d, take, t):
    scene, plan_ = take["scene"], take["plan"]
    d.rectangle([0, 0, W - 1, WORKSHOP_H - 1], fill=BG)
    d.text((W - 1 - len(scene["id"]) * CW, 1), scene["id"], font=FONT, fill=DOT)
    if scene["beats"]:  # in-between beats: captioned placeholders, one after another
        beat = scene["beats"][min(int(t / scene["video"] * len(scene["beats"])), len(scene["beats"]) - 1)]
        text = f"~ {beat} ~"
        d.text((1, 1), text, font=FONT, fill=DOT)
    for prop, slot, shown, until in plan_["shelf"]:
        if shown <= t < until:
            box(d, slot, prop, WHITE, INK, DOT)
    conductor, carried = where(take, "main", t)
    bots = [("main", conductor, carried)] + [(c, *where(take, c, t)) for c in plan_["label"] if c != "main"]
    centre = lambda bot, pos: (pos[0] + box_w(plan_["label"][bot]) // 2, pos[1] + LH // 2)
    for bot, pos, _ in bots:  # sub-agents in the frame hang on their dotted line to the conductor
        if bot != "main" and -box_w(plan_["label"][bot]) < pos[0] < W:
            dotted(d, centre("main", conductor), centre(bot, pos))
    for bot, pos, carried in bots:
        box(d, pos, plan_["label"][bot], BOTS[bot.partition(":")[0]], WHITE)
        if carried:
            chip(d, pos, carried)


def draw_band(d, lines, ink=INK):
    d.rectangle([0, BAND_Y, W - 1, TERM_Y - 1], fill=BAND)
    for i, line in enumerate(lines):
        d.text(((W - len(line) * 6) // 2, BAND_Y + 1 + i * 12), line, font=CAPFONT, fill=ink)


def draw_caption(d, take, t, fade=0.6):
    """The previous caption fades out, then the scene's fades in, in quarter steps."""
    if take["prev"] is take["scene"] or t >= fade:
        return draw_band(d, take["scene"]["caption"])
    half = fade / 2
    old = t < half
    u = math.floor((t if old else t - half) / half * 4) / 4
    ink = tuple(round(lerp(i, b, u if old else 1 - u)) for i, b in zip(INK, BAND))
    draw_band(d, take["prev"]["caption"] if old else take["scene"]["caption"], ink)


def draw_terminal(d, take, t, typing):
    """One shell session: the earlier scenes' lines stay and scroll up, never cleared."""
    d.rectangle([0, TERM_Y, W - 1, H - 1], fill=TERM_BG)
    lines, dur = take["scene"]["terminal"], take["scene"]["video"]
    shown = list(take["history"])
    for i, line in enumerate(lines):
        start = line_start(i, len(lines), dur)
        if t < start:
            break
        human = line.startswith(("> ", "$ "))
        shown.append((line[: 2 + int((t - start) * 14)] if typing and human else line, human))
    shown = shown[-TERM_ROWS:]
    for row, (line, human) in enumerate(shown):
        d.text((1, TERM_Y + row * LH), line, font=FONT, fill=TERM_FG if human else TERM_DIM)
    cursor = (1 + len(shown[-1][0]) * CW, TERM_Y + (len(shown) - 1) * LH) if shown else (1, TERM_Y)
    if int((take["t0"] + t) * 2) % 2 == 0 and cursor[0] + CW <= W:
        d.rectangle([cursor[0], cursor[1], cursor[0] + CW - 2, cursor[1] + LH - 1], fill=TERM_FG)


def frame(take, t, mode):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    draw_workshop(d, take, t)
    draw_caption(d, take, t)
    draw_terminal(d, take, t, MODES[mode]["typing"])
    return img


def takes(scenes):
    """The film as one take: each scene starts from the previous scene's end state (the first
    from its own), with the shell session so far and its start time in the film."""
    history, prev, t0 = [], scenes[0], 0
    for scene in scenes:
        yield dict(scene=scene, prev=prev, history=history[-TERM_ROWS:], plan=plan(scene, prev), t0=t0)
        history = history + [(line, line.startswith(("> ", "$ "))) for line in scene["terminal"]]
        prev, t0 = scene, t0 + scene["video"]


def frames(scenes, mode):
    fps = MODES[mode]["fps"]
    for take in takes(scenes):
        for i in range(round(take["scene"]["video"] * fps)):
            yield frame(take, i / fps, mode)


# ---------- outputs ----------
def write_gif(scenes, out):
    m = MODES["preview"]
    runs = []  # [native frame, frame count]: identical frames in a row are stored once
    for f in frames(scenes, "preview"):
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
    for k, take in enumerate(takes(scenes)):  # each scene's last preview frame, its end state, in order
        still = frame(take, (round(take["scene"]["video"] * fps) - 1) / fps, "preview")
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
    scrub(scenes, values, identity(args.scrub_identity))
    out = pathlib.Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    if args.preview:
        write_gif(scenes, out / "preview.gif")
    elif args.contact_sheet:
        write_contact_sheet(scenes, out / "contact-sheet.png")
    else:
        write_mp4(scenes, out / "movie.mp4")


if __name__ == "__main__":
    main()
