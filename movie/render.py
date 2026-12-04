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
its start animates the change from the previous scene's end state; nothing cuts. A scene is
drawn as the animatic (labelled boxes) or polished (the HD pixel bots of sprites.py, with a
curtain and stage lights); where the drawing changes, the bots dissolve from one to the other.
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
from PIL import BdfFontFile, Image, ImageChops, ImageDraw, ImageFont

import sprites

HERE = pathlib.Path(__file__).resolve().parent

W, H = 216, 270
WORKSHOP_H, BAND_H, TERM_H = 140, 26, 104
BAND_Y = WORKSHOP_H
TERM_Y = WORKSHOP_H + BAND_H
CW, LH = 5, 8  # cell width and line height of the 5x8 font
COLS = W // CW  # 43
TERM_ROWS = TERM_H // LH  # 13
CAP_COLS, CAP_ROWS = W // 6, 2  # 36 columns of the 6x12 font, two lines
# The one set: the conductor's spot, the sub-agents' two rows, the props' shelf rows. A bot's
# spot is where its feet are: the bottom centre of its box, or of its sprite.
HOME, CAST_Y, SET_Y, SET_ROWS = (W // 2, 16 + LH), 40, 68, 6
CHIP_DY = LH + 3  # in the animatic, a carried prop hangs just below its bot
FLOOR = 64  # polished: the bots stand on the floor above the shelf
STAGE = (W // 2, FLOOR)  # polished: the conductor's spot
LIFT, GLOW, SPARK = 2.4, 0.6, 0.6  # seconds: the curtain lifting, a bot lighting up, its spark

BG = (251, 250, 246)
BAND = (239, 233, 220)
INK = (43, 43, 58)
DOT = (122, 122, 138)
TERM_BG = (43, 43, 58)
TERM_FG = (243, 238, 226)
TERM_DIM = (150, 150, 168)
WHITE = (255, 255, 255)
CURTAIN = ((112, 22, 38), (160, 34, 54), (198, 62, 76))  # velvet: dark, base, light
GOLD, GOLD_DARK = (255, 209, 102), (217, 168, 48)
SPRITES = {  # cast entry, or else its role: the sprite of 01's sheet; sub-agents are half size
    "main": "conductor", "R:std": "standards", "R:sec": "security", "R": "spec",
    "I": "implementer", "M": "merger", "sub": "conductor",
}
LOOKS = {"drawing": ("animatic", "polished"), "curtain": ("open", "closed"), "lights": ("on", "off")}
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


def caption_lines(scene, field, values, rows=CAP_ROWS):
    lines = textwrap.wrap(fill(scene.get(field, ""), scene, values), CAP_COLS)
    if len(lines) > rows:
        raise SystemExit(f"scene {scene['id']}: {field} must fit {rows} lines of {CAP_COLS} columns")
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


def stage_slots(cast):
    """Polished: the conductor stands mid-floor, its crew in two groups on either side."""
    left = (len(cast) + 1) // 2
    xs = [8 + (i + 0.5) * 80 / left for i in range(left)]
    xs += [128 + (i + 0.5) * 80 / (len(cast) - left) for i in range(len(cast) - left)]
    return [(round(x), FLOOR) for x in xs]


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
    labels = [c.partition(":")[2] for c in cast]
    if s.get("drawing") == "polished":
        slots, home = stage_slots(cast), STAGE
    else:
        slots, home = [(x + box_w(b) // 2, y + LH) for b, (x, y) in
                       zip(labels, flow(labels, CAST_Y, 2, 14, 6, "cast", s["id"], True))], HOME
    return dict(home=home, cast=dict(zip(cast, slots)),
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
        look = {k: s.get(k, allowed[0]) for k, allowed in LOOKS.items()}
        for k, allowed in LOOKS.items():
            if look[k] not in allowed:
                raise SystemExit(f"scene {s['id']}: {k} must be one of {', '.join(allowed)}")
        out.append(dict(id=s["id"], video=s["video"], beats=beats, caption=caption_lines(s, "caption", values),
                        title=caption_lines(s, "title", values, 3), **look,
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
    for field in ("cast", "props", "terminal", "beats", "caption", "title"):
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


def typed_by(lines, i, dur):
    """When the human has typed the scene's terminal line i."""
    return line_start(i, len(lines), dur) + len(lines[i]) / 14


def sprite(bot, carry=False, awake=True):
    role = SPRITES.get(bot) or SPRITES[bot.partition(":")[0]]
    return sprites.sprite(role, half=bot != "main", carry=carry, awake=awake)


def half_width(drawing, bot, label):
    return (box_w(label) if drawing == "animatic" else sprite(bot)[0].width) // 2 + 1


def chip_at(drawing, bot, label, pos, prop):
    """Where a bot at pos holds prop: hanging below its box, or above its head in its gloves."""
    if drawing == "animatic":
        return pos[0] - box_w(label) // 2, pos[1] - LH + CHIP_DY
    _, marks = sprite(bot, carry=True)
    grip = (pos[0] + marks["grip"][0] - marks["feet"][0], pos[1] + marks["grip"][1] - marks["feet"][1])
    return grip[0] - box_w(prop) // 2, grip[1] + 1 - LH


def above(drawing, bot, label, prop, slot):
    """Where a bot stands to put prop down on slot: chip_at, the other way round."""
    held = chip_at(drawing, bot, label, (0, 0), prop)
    return slot[0] - held[0], slot[1] - held[1]


def wing(drawing, bot, label, slot):
    """The nearer wing, just off the frame edge, at the slot's height."""
    off = 2 * half_width(drawing, bot, label)
    return (-off, slot[1]) if slot[0] < W // 2 else (W + off, slot[1])


def plan(scene, prev):
    """The change from prev's end state to the scene's, at the scene's start.

    Sub-agents walk in from the wings, off to them, or to a new spot. Every prop is carried by
    a bot: a new one by a sub-agent on stage (in turn) or else the conductor, which also
    carries props off the set or to a new spot, and fetches each line the human types. When
    the lights come on, the bots wake: the conductor as it fetches the first typed line, a
    sub-agent as the conductor hands it a new prop to carry (a leftover one near the end).
    The curtain lifts once the first line is typed into the session ("> "), or falls at once.
    Returns each bot's start and moves [(t0, t1, from, to, chip)], each prop's shelf spans
    [(label, slot, shown from, shown until)], each bot's wake time and drawing, and the curtain.
    """
    dur, inf = scene["video"], math.inf
    polished = scene["drawing"] == "polished"
    walk = min(1.6 if polished else 1.2, 0.25 * dur)
    label = {c: c.partition(":")[2] for c in [*prev["cast"], *scene["cast"]]} | {"main": "main"}
    look = {c: scene["drawing"] if c == "main" or c in scene["cast"] else prev["drawing"] for c in label}
    # a job: (earliest, its legs [(to, chip)], marks [(entry, field, leg, 0 its start | 1 its end)]);
    # earliest may be an entry, [time], that a job scheduled before it fills in
    start, jobs = {"main": prev["home"]}, {"main": [(0, [(scene["home"], None)], [])]}
    for c in label:
        if c == "main":
            continue
        a = prev["cast"].get(c) or wing(look[c], c, label[c], scene["cast"][c])
        b = scene["cast"].get(c) or wing(look[c], c, label[c], prev["cast"][c])
        start[c], jobs[c] = a, [(0, [(b, None)], [])]
    home = lambda bot: scene["cast"].get(bot, scene["home"])
    put_at = lambda bot, prop, slot: above(scene["drawing"], bot, label[bot], prop, slot)
    shelf, subs = [], list(scene["cast"])
    for prop, old in prev["props"].items():
        new = scene["props"].get(prop)
        if new == old:
            shelf.append([prop, old, 0, inf])
            continue
        gone = [prop, old, 0, None]  # off the shelf as the conductor picks it up
        dest = put_at("main", prop, new) if new else (W - 12, put_at("main", prop, old)[1])  # to a new spot, or the wing
        legs, marks = [(put_at("main", prop, old), None), (dest, prop), (scene["home"], None)], [(gone, 3, 1, 0)]
        if new:
            moved = [prop, new, None, inf]
            marks.append((moved, 2, 1, 1))
            shelf.append(moved)
        shelf.append(gone)
        jobs["main"].append((walk, legs, marks))
    lines, n = scene["terminal"], len(scene["terminal"])
    waking = prev["lights"] == "off" and scene["lights"] == "on"
    on = -inf if scene["lights"] == "on" and not waking else inf
    wake = {c: [on] for c in label}
    asleep = [c for c in subs if c in prev["cast"]] if waking else []
    lift = prev["curtain"] == "closed" and scene["curtain"] == "open"
    last = min(0.95 * dur, dur - 0.15)  # the end state stands by the last frame, at 10 fps too
    lifting = min(LIFT, 0.5 * last)
    curtain_at = min(next((typed_by(lines, i, dur) for i, _ in typed(lines) if lines[i].startswith("> ")), 0),
                     last - lifting) if lift else 0
    new = [p for p in scene["props"] if p not in prev["props"]]
    lit = curtain_at + lifting if lift else walk  # the first prop is handed over once the stage shows
    for k, prop in enumerate(new):
        put = [prop, scene["props"][prop], None, inf]
        shelf.append(put)
        if k < len(asleep):  # the conductor hands it to a dark bot, which lights up and puts it down
            bot = asleep[k]
            side = 1 if scene["cast"][bot][0] < scene["home"][0] else -1
            beside = (scene["cast"][bot][0] + side * (half_width(scene["drawing"], bot, label[bot])
                                                      + half_width(scene["drawing"], "main", "main") + 2),
                      scene["cast"][bot][1])
            earliest = lit + k * max(0.75 * dur - lit, 0) / len(new)
            jobs["main"].append((earliest, [(beside, prop), (scene["home"], None)], [(wake[bot], 0, 0, 1)]))
            jobs[bot].append((wake[bot], [(put_at(bot, prop, put[1]), prop), (home(bot), None)], [(put, 2, 0, 1)]))
            continue
        bot = subs[k % len(subs)] if subs else "main"
        jobs[bot].append((walk, [(put_at(bot, prop, put[1]), prop), (home(bot), None)], [(put, 2, 0, 1)]))
    for k, bot in enumerate(asleep[len(new):]):  # no prop for it: it lights up near the end
        wake[bot][0] = (0.7 + 0.05 * k) * dur
    fetch = (scene["home"][0], WORKSHOP_H - 2 if polished else WORKSHOP_H - CHIP_DY)
    for k, (i, chip) in enumerate(typed(lines)):
        woken = [(wake["main"], 0, 0, 1)] if waking and k == 0 else []
        jobs["main"].append((typed_by(lines, i, dur), [(fetch, None), (scene["home"], "> " + chip)], woken))
    if waking and not typed(lines):
        wake["main"][0] = 0
    legs = max(sum(len(j[1]) for j in js if j[0] != 0) for js in jobs.values())
    leg = min(0.9 if polished else 0.6, (0.9 * dur - walk) / max(legs, 1))
    moves = {}
    for bot, js in jobs.items():  # the conductor first: its marks fill in the others' earliest
        t, pos, moves[bot] = 0.0, start[bot], []
        for earliest, path, marks in sorted(js, key=lambda j: j[0][0] if isinstance(j[0], list) else j[0]):
            t = max(t, earliest[0] if isinstance(earliest, list) else earliest)
            first = len(moves[bot])
            for to, chip in path:
                span = walk if earliest == 0 else leg
                moves[bot].append([t, t + span, pos, to, chip])
                t, pos = t + span, to
            for entry, field, i, end in marks:
                entry[field] = moves[bot][first + i][end]
    end = max([m[1] for ms in moves.values() for m in ms] + [w[0] + GLOW for w in wake.values() if abs(w[0]) < inf] + [0])
    if end > last:  # a crowded scene: everything faster
        squeeze = last / end
        for m in (m for ms in moves.values() for m in ms):
            m[0], m[1] = m[0] * squeeze, m[1] * squeeze
        for entry in shelf:
            entry[2], entry[3] = entry[2] * squeeze, entry[3] * squeeze
        for w in wake.values():
            w[0] *= squeeze
    closed = lambda s: 1.0 if s["curtain"] == "closed" else 0.0
    return dict(start=start, moves=moves, label=label, shelf=shelf, look=look, walk=walk,
                wake={c: w[0] for c, w in wake.items()},
                curtain=(closed(prev), closed(scene), curtain_at, lifting if lift else 1 / 30))


def where(take, bot, t):
    """The bot's spot at time t, the chip in its hands, if any, and its step (0 or 1) as it walks."""
    pos = take["plan"]["start"][bot]
    for t0, t1, a, b, chip in take["plan"]["moves"][bot]:
        if t < t0:
            break
        if t < t1:
            u = ease((t - t0) / (t1 - t0))
            return (round(lerp(a[0], b[0], u)), round(lerp(a[1], b[1], u))), chip, int(math.dist(a, b) * u / 3) % 2
        pos = b
    return pos, None, 0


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
    """A carried prop, or what the human typed (terminal colours), its box at pos."""
    typed_in = label.startswith("> ")
    box(d, pos, label, TERM_BG if typed_in else WHITE, TERM_FG if typed_in else INK, DOT)


def anchor(drawing, bot, label, pos, carrying):
    """Where a sub-agent's dotted line ends: its box's centre, or its sprite's head (the
    conductor's baton tip, or its head while its hands are full)."""
    if drawing == "animatic":
        return pos[0], pos[1] - LH // 2
    _, marks = sprite(bot, carry=carrying)
    mark = marks["tip"] if "tip" in marks else marks["top"]
    return pos[0] + mark[0] - marks["feet"][0], pos[1] + mark[1] - marks["feet"][1]


def draw_bot(img, d, drawing, bot, label, pos, carried, step, awake):
    if drawing == "animatic":
        box(d, (pos[0] - box_w(label) // 2, pos[1] - LH), label, BOTS[bot.partition(":")[0]], WHITE)
        if carried:
            chip(d, chip_at(drawing, bot, label, pos, carried), carried)
        return
    pos = (pos[0], pos[1] - step)
    if carried:
        chip(d, chip_at(drawing, bot, label, pos, carried), carried)
    image, marks = sprite(bot, carry=bool(carried), awake=awake)
    img.paste(image, (pos[0] - marks["feet"][0], pos[1] - marks["feet"][1]), image)


BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]
DISSOLVE = Image.new("L", (W, WORKSHOP_H))
DISSOLVE.putdata([BAYER[y % 4][x % 4] for y in range(WORKSHOP_H) for x in range(W)])


def dissolve(img, old, new, u):
    """Draw the bot both ways on clear layers, then show new on a growing share of the pixels."""
    k = round(u * 16)
    show = DISSOLVE.point(lambda v: 255 if v < k else 0)
    for layer, mask in ((old, ImageChops.invert(show)), (new, show)):
        img.paste(layer, (0, 0), ImageChops.multiply(layer.getchannel("A"), mask))


def light(take, t):
    """How lit the stage is, 0 dark to 1 lit, in eighths: each awake bot adds its share."""
    wake = take["plan"]["wake"].values()
    return round(sum(min(max((t - w) / GLOW, 0), 1) if abs(w) < math.inf else float(w < 0) for w in wake)
                 / len(wake) * 8) / 8


def darken(img, level):
    if level < 1:
        stage = img.crop((0, 0, W, WORKSHOP_H))
        img.paste(Image.blend(Image.new("RGB", stage.size, sprites.DARK), stage, 0.1 + 0.9 * level ** 1.5), (0, 0))


def draw_curtain(d, take, t):
    """The velvet curtain, closed over the whole workshop, its title on it; it lifts as a whole."""
    was, now, at, span = take["plan"]["curtain"]
    closed = lerp(was, now, ease((t - at) / span))
    if closed <= 0:
        return
    bottom = round(closed * (WORKSHOP_H + 4)) - 4  # the fringe goes out of sight too
    for x in range(W):
        fold = x % 14
        d.line([(x, 0), (x, bottom - 1)], fill=CURTAIN[2] if fold < 2 else CURTAIN[0] if fold > 10 else CURTAIN[1])
    d.rectangle([0, bottom, W - 1, bottom + 1], fill=GOLD)
    for x in range(0, W, 3):
        d.rectangle([x, bottom + 2, x + 1, bottom + 3], fill=GOLD_DARK)
    lines = take["scene"]["title"] if now else take["prev"]["title"]
    top = bottom - WORKSHOP_H // 2 - len(lines) * 6
    for i, line in enumerate(lines):
        x = (W - len(line) * 6) // 2
        d.text((x + 1, top + i * 12 + 1), line, font=CAPFONT, fill=CURTAIN[0])
        d.text((x, top + i * 12), line, font=CAPFONT, fill=GOLD)


def draw_workshop(img, d, take, t):
    scene, plan_ = take["scene"], take["plan"]
    d.rectangle([0, 0, W - 1, WORKSHOP_H - 1], fill=BG)
    if scene["drawing"] == "animatic":
        d.text((W - 1 - len(scene["id"]) * CW, 1), scene["id"], font=FONT, fill=DOT)
        if scene["beats"]:  # in-between beats: captioned placeholders, one after another
            beat = scene["beats"][min(int(t / scene["video"] * len(scene["beats"])), len(scene["beats"]) - 1)]
            d.text((1, 1), f"~ {beat} ~", font=FONT, fill=DOT)
    for prop, slot, shown, until in plan_["shelf"]:
        if shown <= t < until:
            box(d, slot, prop, WHITE, INK, DOT)
    darken(img, light(take, t))
    bots = {c: where(take, c, t) for c in plan_["label"]}
    awake = {c: t >= plan_["wake"][c] for c in bots}
    label, look = plan_["label"], plan_["look"]
    conductor, held, _ = bots["main"]
    for c, (pos, carried, _) in bots.items():  # sub-agents in the frame hang on their dotted line
        if c != "main" and awake[c] and -half_width(look[c], c, label[c]) < pos[0] < W + half_width(look[c], c, label[c]):
            dotted(d, anchor(look[c], "main", "main", conductor, bool(held)), anchor(look[c], c, label[c], pos, bool(carried)))
    changing = take["prev"]["drawing"] != scene["drawing"] and t < plan_["walk"]
    for c, (pos, carried, step) in bots.items():
        if changing and c in take["prev"]["cast"] | {"main": 0} and look[c] == scene["drawing"]:
            old, new = (Image.new("RGBA", (W, WORKSHOP_H)) for _ in range(2))
            for layer, drawing in ((old, take["prev"]["drawing"]), (new, scene["drawing"])):
                draw_bot(layer, ImageDraw.Draw(layer), drawing, c, label[c], pos, carried, step, awake[c])
            dissolve(img, old, new, ease(t / plan_["walk"]))
        else:
            draw_bot(img, d, look[c], c, label[c], pos, carried, step, awake[c])
        if look[c] == "polished" and 0 <= t - plan_["wake"][c] < SPARK:  # a bot lights up: a spark
            x, y = anchor("polished", c, label[c], pos, bool(carried))
            for dx, dy in ((0, -4), (0, -6), (-2, -5), (2, -5)):
                d.point((x + dx, y + dy), fill=GOLD)
    draw_curtain(d, take, t)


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
    draw_workshop(img, d, take, t)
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
