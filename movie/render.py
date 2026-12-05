#!/usr/bin/env -S uv run --locked --no-python-downloads --script
# /// script
# requires-python = "==3.14.*"
# dependencies = [
#     "pillow==12.0.0",
#     "imageio-ffmpeg==0.6.0",
# ]
# ///
"""Render the movie "How to get your work done with agents" from the scene file and the values file.

Run from the repo root:
  uv run --locked --no-python-downloads movie/render.py                  # full: out/movie.mp4 and out/movie.gif
  uv run --locked --no-python-downloads movie/render.py --preview        # out/preview.gif, native size
  uv run --locked --no-python-downloads movie/render.py --contact-sheet  # out/contact-sheet.png
  ... --scene S10 [--scene S0a]                                           # only the named scenes, any mode

Every frame is drawn on the native 540x675 canvas (the caption band on top, the workshop, the
terminal below) with Pillow, no antialiasing, in the Spleen bitmap fonts (the human's terminal lines
in Sony Fixed), then integer-upscaled.
The film opens on a dark stage with the presenter card, then the title fades in on the curtain.
It ends on the bow, a file zoom into the README's GIF of the film, and the curtain falling with the end card.
The caption band reads as a book's chapter title over a short phase description; the terminal
reads as a dialogue, each turn under its speaker's label, one exchange at a time.
The film is one take on one stage: each scene states its end state (cast and props), and
its start animates the change from the previous scene's end state; nothing cuts. A scene is
drawn as the animatic (labelled boxes) or polished (the HD pixel bots of sprites.py, with a
curtain); where the drawing changes, the bots dissolve from one to the other. The stage and the
terminal take turns: only one half is active at a time, the other greyed out.
The props are files, drawn as a file tree like `tree` prints it, only the branch being worked
on open. A sub-agent is on stage only while it has work, its name card shown as it enters;
a scene may call sub-agents in turn, while a file zoom over the tree fills with their reports.
Before anything is written, the scrub check refuses any string to be drawn that holds a
forbidden value; it reads the username and the origin remote from git for that alone.
"""
import argparse
import functools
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

W, H = 540, 675
BAND_H, WORKSHOP_H, TERM_H = 65, 350, 260  # 26/140/104 of 270, stacked in this order
WORKSHOP_Y = BAND_H
TERM_Y = BAND_H + WORKSHOP_H
CW, LH = 8, 16  # the stage's font (spleen-8x16): boxes, chips, the file tree, name cards
TCW, TLH = 12, 24  # the terminal's and the caption's font (spleen-12x24)
COLS = W // TCW  # 45
TERM_ROWS = TERM_H // TLH  # 10
CAP_ROWS = 2
# The one set: the conductor's spot, the sub-agents' two rows, the file tree's rows. A bot's
# spot is where its feet are: the bottom centre of its box, or of its sprite.
HOME, CAST_Y = (W // 2, 60), 100
TREE_X, TREE_Y, IND = 8, 172, 4 * CW  # the tree's left edge, its top and one level's indent
TREE_ROWS = (WORKSHOP_H - TREE_Y) // LH  # 11
ZOOM_BOX = (4, TREE_Y - 4, W - 5, WORKSHOP_H - 5)  # a file zoom's overlay, over the tree
ZOOM_COLS, ZOOM_ROWS = (W - 18) // CW, TREE_ROWS - 2  # its rows, below the file's name
CHIP_DY = LH + 3  # in the animatic, a carried prop hangs just below its bot
FLOOR = 160  # polished: the bots stand on the floor above the file tree
STAGE = (W // 2, FLOOR)  # polished: the conductor's spot
# Seconds, slow enough to follow every move: a walk, a leg of a carry, the curtain lifting,
# a name card, typing (characters a second), an output line, the caption's fade.
WALK, LEG, LIFT, CARD, TYPE, LINE, FADE = 3.2, 1.8, 4.8, 4.0, 7, 1.2, 1.2
# A switch of the active half: the handover (one half greys out, then the other lights up), then
# the pause before anything in the newly active half moves.
HANDOVER, PAUSE = 0.15, 0.5
# The review climax: a file zoom grows out of its tree line (and shrinks back) in ZOOM seconds;
# the called reviewers work WORK seconds side by side once the last has its code.
ZOOM, WORK = 1.2, 3.0
# what a called sub-agent takes, by cast entry or else its role (a Risk Scout its question, the plan's
# reviewer the plan, a code reviewer the code, an implementer its ticket, the Merger the branch), what
# it hands back, the fix, and an answer the conductor writes into a file zoom by itself
CHIPS = {"sub": "question", "R:plan": "plan", "R": "code", "I": "ticket", "M": "branch", "report": "report",
         "fix": "fix", "answer": "answer"}
# The terminal: the last line of an exchange is read before it clears, then a moment of empty
# screen before the next exchange.
READ, GAP = 1.2, 0.6
# The title opening: the presenter card on a dark stage, then the title fades in on the curtain
# (in quarter steps) and a light sweeps across it.
PRESENT, TITLE_FADE, TITLE = 4.0, 2.0, 7.0
END = 4.0  # the ending: the end card stands on the fallen curtain
CREDIT_Y = WORKSHOP_H - 14  # the credits: where the cast stands, in front of the curtain's fringe

BG = (251, 250, 246)
BAND = (239, 233, 220)
FLOOR_BG, GRID = (233, 236, 242), (207, 213, 226)  # mock-up H: the floor, its lines (rgba(70,90,140,0.16) on it)
INK = (28, 35, 51)  # text and outlines on the floor
DOT = (91, 100, 119)  # muted: dotted lines, rails, a card's role
TERM_BG = (43, 43, 58)
TERM_FG = (243, 238, 226)
WHITE = (255, 255, 255)
COLOURS = {  # terminal colours, by kind of line
    "prompt": (122, 122, 138), "typing": WHITE, "answer": (98, 222, 120), "question": (92, 208, 230),
    "file": (240, 206, 92), "result": (222, 130, 230), "error": (240, 96, 96), "output": (200, 196, 186),
    "skill": WHITE, "claude": (236, 146, 96), "you": (150, 172, 255),  # a skill's text, the speaker labels
}
BADGE = (124, 104, 230)  # a skill the human starts: a filled badge
LABELS = {"claude": "Claude", "you": "You"}
DARK, SWEEP = (14, 12, 18), (255, 246, 214)  # the dark stage of the opening, the light sweeping the title
CURTAIN = ((112, 22, 38), (160, 34, 54), (198, 62, 76))  # velvet: dark, base, light
GOLD, GOLD_DARK = (255, 209, 102), (217, 168, 48)
SPRITES = {  # cast entry, or else its role: the sprite of 01's sheet; sub-agents are half size
    "main": "conductor", "R:std": "standards", "R:sec": "security", "R": "spec",
    "I": "implementer", "M": "merger", "sub": "conductor",
}
LOOKS = {"drawing": ("animatic", "polished"), "curtain": ("open", "closed")}
BOTS = {  # cast role: box colour
    "main": (139, 124, 246),
    "sub": (122, 122, 138),
    "R": (74, 144, 226),
    "I": (242, 201, 76),
    "M": (229, 127, 168),
}
CARDS = {  # role: its name card, its nickname and one-line role, as it enters
    "conductor": ("The Conductor", "the main agent, runs the skills"),
    "standards": ("The Standard Bearer", "checks the code against the house rules"),
    "spec": ("The Spec Keeper", "checks it does what was asked"),
    "security": ("The Security Sheriff", "the police bot"),
    "implementer": ("The Codesmith", "writes the code, one ticket at a time"),
    "merger": ("The Merge Master", "brings finished work home"),
}
VALUE_RE = re.compile(r"\{([A-Za-z0-9_.]+)\}")

MODES = {  # fps, upscale, typing animation
    "video": dict(fps=30, scale=2, typing=True),
    "preview": dict(fps=10, scale=1, typing=False),
}


# ---------- fonts ----------
def load_bdf(name):
    with tempfile.TemporaryDirectory() as tmp:
        with open(HERE / "fonts" / f"{name}.bdf", "rb") as fp:
            BdfFontFile.BdfFontFile(fp).save(f"{tmp}/{name}")
        return ImageFont.load(f"{tmp}/{name}.pil")


FONT = load_bdf("spleen-8x16")
TFONT = load_bdf("spleen-12x24")
# The human's terminal lines, in a face of their own on the same 12x24 cell: Sony Fixed 12x24
# (-Sony-Fixed-Medium-R-Normal--24-170-100-100-C-120-ISO8859-1), by Sony Corp., 1989, from
# X.Org's font-sony-misc 1.0.4, unchanged; its permission notice is in fonts/LICENSE-sony.
HFONT = load_bdf("sony-fixed-12x24")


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


def exchanges(scene, values):
    """The terminal's lines and where each exchange starts: blank lines part the exchanges, and
    each must fit the terminal, its speaker labels included."""
    text = fill(scene.get("terminal", ""), scene, values).strip("\n")
    lines, breaks = [], []
    for part in re.split(r"\n[ \t]*\n", text):
        if not part.strip():
            continue
        exchange = part.splitlines()
        if (len(dialogue(zip(exchange, kinds(exchange)))) > TERM_ROWS or any(len(x) > COLS for x in exchange)
                or any(len(x) > COLS - 2 for x, k in zip(exchange, kinds(exchange)) if k == "skill")):
            raise SystemExit(f"scene {scene['id']}: each terminal exchange must fit {TERM_ROWS} rows of {COLS} "
                             f"columns, a speaker label above each turn (a skill's line {COLS - 2} columns)")
        breaks.append(len(lines))
        lines += exchange
    return lines, breaks


def caption_lines(scene, field, values, rows=CAP_ROWS, cols=COLS):
    lines = textwrap.wrap(fill(scene.get(field, ""), scene, values), cols)
    if len(lines) > rows:
        raise SystemExit(f"scene {scene['id']}: {field} must fit {rows} lines of {cols} columns")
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


def crew_slots(s, crew):
    """The slots of the sub-agents crew, as role:label, on the scene's drawing of the set."""
    for c in crew:
        role, _, label = c.partition(":")
        if role not in BOTS or role == "main" or not label:
            raise SystemExit(f"scene {s['id']}: cast {c!r} must be role:label, role one of "
                             f"{', '.join(r for r in BOTS if r != 'main')} (the conductor is always on stage)")
    labels = [c.partition(":")[2] for c in crew]
    if s.get("drawing") == "polished":
        return dict(zip(crew, stage_slots(crew)))
    return dict(zip(crew, [(x + box_w(b) // 2, y + LH) for b, (x, y) in
                           zip(labels, flow(labels, CAST_Y, 2, 24, 8, "cast", s["id"], True))]))


def stage_slots(cast):
    """Polished: the conductor stands mid-floor, its crew in two groups on either side."""
    left = (len(cast) + 1) // 2
    xs = [20 + (i + 0.5) * 200 / left for i in range(left)]
    xs += [320 + (i + 0.5) * 200 / (len(cast) - left) for i in range(len(cast) - left)]
    return [(round(x), FLOOR) for x in xs]


def end_state(s, values):
    """The scene's cast (sub-agents, as role:label) and props, with their slots on the set."""
    cast, props = [fill(c, s, values) for c in s.get("cast", [])], [fill(p, s, values) for p in s.get("props", [])]
    for what, names in (("cast", cast), ("props", props)):
        if len(set(names)) < len(names):
            raise SystemExit(f"scene {s['id']}: {what} names must be unique")
    home = STAGE if s.get("drawing") == "polished" else HOME
    if s.get("curtain") == "closed":  # the conductor waits in the wing until the curtain lifts
        home = wing(s.get("drawing", LOOKS["drawing"][0]), "main", "main", (0, home[1]))
    layout(props, props[-1] if props else None, s["id"])  # the end state's tree must fit
    return dict(home=home, cast=crew_slots(s, cast), props=props)


# ---------- the file tree ----------
def name_of(path):
    """A file's name as its tree line shows it: its last part, a folder with its slash."""
    return path.rstrip("/").rpartition("/")[2] + ("/" if path.endswith("/") else "")


def layout(paths, active, scene_id):
    """The tree's lines, as `tree` prints them: [(depth, rails, last, text, path)], where rails
    says for each level above whether its line goes on, text is "…" for folded entries and
    path is the entry's path (a folder ends with "/"). Only the folders on the active path are
    open, the others show "name/ …"; if that is still too long, the open folders fold their
    other entries to one "…" line, from the root down, until the tree fits its rows."""
    root = {}
    for p in paths:
        node, parts = root, p.rstrip("/").split("/")
        for i, part in enumerate(parts):
            node = node.setdefault(part + ("/" if i < len(parts) - 1 or p.endswith("/") else ""), {})
    on = lambda path: bool(active) and active.startswith(path) and (path == active or path.endswith("/"))

    def lines(node, depth, rails, prefix, fold):
        names = sorted(node, key=str.lower)
        if depth < fold and len(names) > 1:  # the active entry and one "…" for the rest
            names = [n for n in names if on(prefix + n)][:1] + ["…"]
        out = []
        for k, n in enumerate(names):
            last, path = k == len(names) - 1, prefix + n
            if n == "…":
                out.append((depth, rails, last, "…", None))
                continue
            opened = on(path)
            out.append((depth, rails, last, n + (" …" if node[n] and not opened else ""), path))
            if opened:
                out += lines(node[n], depth + 1, rails + (not last,), path, fold)
        return out

    deepest = max((p.count("/") for p in paths), default=0) + 1
    for fold in range(deepest + 1):
        out = lines(root, 0, (), "", fold)
        if len(out) <= TREE_ROWS:
            for depth, _, _, text, _ in out:
                if tree_x(depth) + len(text) * CW > W:
                    raise SystemExit(f"scene {scene_id}: the file tree's line {text!r} is too wide for the stage")
            return out
    raise SystemExit(f"scene {scene_id}: the file tree can't fold to fit {TREE_ROWS} rows")


def tree_x(depth):
    """Where a tree line's name starts: each level indents by one connector, as `tree` does."""
    return TREE_X + depth * IND


def line_of(lines, path):
    """The slot of path's line, or of the nearest line above it in the tree that shows."""
    best = (0, 0)
    for row, (depth, _, _, _, p) in enumerate(lines):
        if p and path.startswith(p) and (p == path or p.endswith("/")):
            best = (tree_x(depth), TREE_Y + row * LH)
    return best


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
        if any(len(b) + 4 > W // CW - 5 for b in beats):  # left of the scene id, on the top line
            raise SystemExit(f"scene {s['id']}: a beat must fit {W // CW - 9} columns")
        look = {k: s.get(k, allowed[0]) for k, allowed in LOOKS.items()}
        for k, allowed in LOOKS.items():
            if look[k] not in allowed:
                raise SystemExit(f"scene {s['id']}: {k} must be one of {', '.join(allowed)}")
        credits = [fill(c, s, values) for c in s.get("credits", [])]
        if (credits or s.get("presenter")) and look["curtain"] != "closed":
            raise SystemExit(f"scene {s['id']}: credits and the presenter card come before the curtain lifts: "
                             f"they need curtain = \"closed\"")
        for c in credits:
            if c != "main" and (c.partition(":")[0] not in BOTS or c.startswith("main:") or not c.partition(":")[2]):
                raise SystemExit(f"scene {s['id']}: credits {c!r} must be main or role:label")
        terminal, breaks = exchanges(s, values)
        called = [fill(c, s, values) for c in s.get("called", [])]
        zoom = fill(s.get("zoom", ""), s, values)
        rows = [fill(r, s, values) for r in s.get("zoom_rows", [])] if zoom else []
        badge = fill(s.get("badge", ""), s, values)
        if len(set(called)) < len(called) or set(called) & set(s.get("cast", [])):
            raise SystemExit(f"scene {s['id']}: called names must be unique and not in its cast")
        if zoom and (zoom not in [fill(p, s, values) for p in s.get("props", [])]
                     or not rows or len(rows) < 1 + len(called)):
            raise SystemExit(f"scene {s['id']}: zoom must be one of its props, with zoom_rows: "
                             f"a journal row, one row per called sub-agent, then any rows the conductor writes")
        if len(rows) > ZOOM_ROWS or any(len(r) > ZOOM_COLS for r in rows) or len(badge) * CW + 8 > W:
            raise SystemExit(f"scene {s['id']}: zoom_rows must fit {ZOOM_ROWS} rows of {ZOOM_COLS} columns, "
                             f"the badge the stage's width")
        if badge and not called:
            raise SystemExit(f"scene {s['id']}: a badge shows while called sub-agents are on: it needs called")
        end_card = [fill(x, s, values) for x in s.get("end_card", [])]
        if end_card and (look["curtain"] != "closed" or len(end_card) > TERM_ROWS + 2
                         or any(len(x) > COLS - 2 for x in end_card)):
            raise SystemExit(f"scene {s['id']}: an end card is on the closed curtain: it needs curtain = \"closed\" "
                             f"and fits {TERM_ROWS + 2} lines of {COLS - 2} columns")
        if s.get("mirror") and not zoom:
            raise SystemExit(f"scene {s['id']}: a mirror is the GIF in its zoom's last row: it needs zoom")
        # the presenter's name is let through on its card only when the values file holds it (R40)
        named = "{opening.presenter}" in s.get("presenter", "") and values.get("opening.presenter")
        out.append(dict(id=s["id"], video=s["video"], beats=beats, credits=credits,
                        caption=caption_lines(s, "caption", values, cols=W // CW - 2),
                        chapter="".join(caption_lines(s, "chapter", values, 1)),
                        presenter=fill(s.get("presenter", ""), s, values), presenter_name=named or None,
                        title=caption_lines(s, "title", values, 3, W // (2 * TCW)), **look,
                        terminal=terminal, breaks=breaks, called=called, calls=crew_slots(s, called),
                        zoom=zoom, zoom_rows=rows, badge=badge, end_card=end_card,
                        mirror=caption_lines(s, "mirror", values, 3, W // (2 * TCW)), **end_state(s, values)))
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
    for field in ("cast", "props", "terminal", "beats", "caption", "title", "called", "end_card", "mirror"):
        yield field, "\n".join(scene[field])
    for field in ("chapter", "zoom", "badge"):
        yield field, scene[field]
    yield "zoom", "\n".join(scene["zoom_rows"])
    yield "chips", "\n".join(CHIPS.values())
    yield "presenter", presents(scene)
    yield "terminal", "\n".join(chip for _, chip in typed(scene["terminal"]))
    yield "tree", "\n".join(name_of(p) for p in scene["props"])
    yield "cards", "\n".join("\n".join(card(c)) for c in ["main", *scene["cast"], *scene["called"], *scene["credits"]])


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
            if field == "presenter" and scene["presenter_name"]:  # R40: the name on its card only
                text = text.replace(scene["presenter_name"], " ")
            for kind, pattern in forbidden.items():
                if field == "zoom" and kind == "finding text":  # paraphrased finding rows in a file zoom
                    continue
                if end_card and kind == "timestamp":
                    pattern = END_CARD_TIMESTAMP
                problem = f"scrub: scene {scene['id']} {field}: {kind}"
                if re.search(pattern, text, re.IGNORECASE) and problem not in problems:
                    problems.append(problem)
    if problems:
        raise SystemExit("\n".join(problems + ["scrub check failed: nothing was written"]))


# ---------- the stage: who moves where, carrying what ----------
def kinds(lines, before="output"):
    """Each terminal line's kind, which gives its colour: what the human types at the shell
    ("prompt") or a skill they start ("skill", a badge), their answers, the agent's questions, what it
    wrote, its results and verdicts, errors, open findings and stopped tickets, or other output. An indented
    line goes on the line before it."""
    out = []
    for line in lines:
        if line.startswith("$ "):
            kind = "prompt"
        elif line.startswith("> "):
            kind = "skill" if line.startswith("> /") else "answer"
        elif line.startswith("  "):
            kind = (out or [before])[-1]
        elif "?" in line or re.match(r" ?[a-z0-9]\) ", line):
            kind = "question"
        elif re.search(r"\b(error|failed|blocked)\b|\b[1-9]\d* open\b|\bstopped: (?!none\b)", line, re.IGNORECASE):
            kind = "error"
        elif line.startswith("wrote "):
            kind = "file"
        elif re.search(r"\b(merged|clean|green|running|resolved|done|closed|findings?|tickets)\b", line, re.IGNORECASE):
            kind = "result"
        else:
            kind = "output"
        out.append(kind)
    return out


HUMAN = ("prompt", "skill", "answer")
FILE_RE = re.compile(r"\.?\b[A-Za-z][\w.-]*/[\w./*-]*|[\w.-]*\w\.(md|toml|py|gif|mp4)\b")


def segments(line, kind):
    """A line as (text, colour, bold) runs: a prompt's "$ " or "> " dim, file names yellow, a
    speaker label bold in its colour."""
    if kind in LABELS:
        return [(line, COLOURS[kind], True)]
    if kind in HUMAN:
        return [(line[:2], COLOURS["prompt"], False),
                (line[2:], COLOURS["typing" if kind == "prompt" else kind], kind != "prompt")]
    runs, at = [], 0
    for m in FILE_RE.finditer(line) if kind not in ("file", "error") else ():
        runs += [(line[at:m.start()], COLOURS[kind], False), (m.group(), COLOURS["file"], False)]
        at = m.end()
    return runs + [(line[at:], COLOURS[kind], False)]


def dialogue(shown):
    """The (line, kind) pairs shown, each turn under its speaker's label: (text, kind) rows."""
    out, who = [], None
    for line, kind in shown:
        speaker = "you" if kind in HUMAN else "claude"
        if speaker != who:
            out.append((LABELS[speaker], speaker))
            who = speaker
        out.append((line, kind))
    return out


def typed(lines):
    """What the human types, by terminal line: (line index, the chip a bot carries from the terminal):
    a skill's whole name, anything else cut to 12 characters."""
    return [(i, line[:2] + (line[2:].split()[0] if line.startswith("> /") else line[2:].strip()[:12]))
            for i, line in enumerate(lines) if line.startswith(("> ", "$ "))]


def role(bot):
    return SPRITES.get(bot) or SPRITES[bot.partition(":")[0]]


def sprite(bot, carry=False):
    return sprites.sprite(role(bot), half=bot != "main", carry=carry)


def card(bot):
    """A bot's name card: its nickname and one-line role; a de-risk sub-agent also shows its label."""
    if bot.startswith("sub:"):
        return "The Risk Scouts", f"{bot.partition(':')[2]}: scouts one open question"
    return CARDS[role(bot)]


def presents(scene):
    """The presenter card's text, or "" for a scene without one."""
    return f"{scene['presenter']} presents" if scene["presenter"] else ""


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


def plan(scene, prev, active, half, line_kinds):
    """The change from prev's end state to the scene's, in turns of one active half at a time.

    First the stage: the curtain lifts on an empty stage and the conductor walks on after it,
    the credits pass in front of a closed curtain, sub-agents the scene calls walk in from the
    wings, their name cards shown, those
    it doesn't walk off, and the conductor carries files off the tree. Then the terminal's
    lines, in runs: after a run that ends in what the human typed, the conductor fetches each
    typed line. Last, every new file is carried to its line in the tree (active is the file
    worked on last, whose branch is open) by a sub-agent on stage, in turn, or else the conductor.
    A curtain that closes falls last, on the whole cast, carrying the end card, and the conductor
    slips off behind it.
    Each half keeps its own clock, which runs only in its turns. On a switch the active half
    greys out, then the other lights up and waits PAUSE before anything in it moves; half is the
    half active as the scene starts. A crowded scene runs its turns faster; its switches keep their pace,
    unless a short scene can't hold them.
    Returns each bot's start and moves [(t0, t1, from, to, chip)], each file's spans in the tree
    [(path, shown from, shown until)], the cards and the credits in stage time, the terminal
    lines' starts in terminal time, and the turns [(half, film time, clock from, clock to)] with
    the switches [(film time, the half lit from then, or None)] in film time.
    """
    dur, inf = scene["video"], math.inf
    walk, leg = (WALK, LEG) if scene["drawing"] == "polished" else (0.75 * WALK, 0.75 * LEG)
    calls = scene["calls"]
    if set(calls) & set(prev["cast"]):
        raise SystemExit(f"scene {scene['id']}: a called sub-agent can't be on stage from the scene before")
    label = {c: c.partition(":")[2] for c in [*prev["cast"], *scene["cast"], *calls]} | {"main": "main"}
    look = {c: scene["drawing"] if c == "main" or c in scene["cast"] or c in calls else prev["drawing"] for c in label}
    # a job: (bot, delay into its turn, the span of each leg, its legs [(to, chip)],
    # marks [(shelf entry, field, leg, 0 its start | 1 its end)])
    curtain_moves, redrawn = prev["curtain"] != scene["curtain"], prev["drawing"] != scene["drawing"]
    falls = curtain_moves and scene["curtain"] == "closed"  # it falls once the stage's work is done
    home = (STAGE if scene["drawing"] == "polished" else HOME) if falls else scene["home"]  # where the conductor works
    start, setup = {"main": prev["home"]}, []
    if home != prev["home"] or redrawn:
        setup.append(("main", LIFT if curtain_moves and not falls else 0, walk,
                      [(home, None)], []))
    for c in label:
        if c == "main":
            continue
        if c in calls:  # it waits in the wing until the conductor calls it
            start[c] = wing(look[c], c, label[c], calls[c])
            continue
        start[c] = prev["cast"].get(c) or wing(look[c], c, label[c], scene["cast"][c])
        to = scene["cast"].get(c) or wing(look[c], c, label[c], prev["cast"][c])  # off once its work is done
        if to != start[c]:
            setup.append((c, 0, walk, [(to, None)], []))
    put_at = lambda bot, prop, slot: above(scene["drawing"], bot, label[bot], name_of(prop), slot)
    shelf = []
    old = layout(prev["props"], active, prev["id"])
    for prop in prev["props"]:
        if prop in scene["props"]:
            shelf.append([prop, 0, inf])
            continue
        gone = [prop, 0, None]  # out of the tree as the conductor picks it up, off to the wing
        at = put_at("main", prop, line_of(old, prop))
        shelf.append(gone)
        setup.append(("main", 0, leg, [(at, None), ((W - 12, at[1]), name_of(prop)), (home, None)],
                      [(gone, 2, 1, 0)]))
    opening = PRESENT + TITLE if scene["presenter"] else 0  # the presenter card, then the title
    credits = [(c, opening + k * (walk + CARD)) for k, c in enumerate(scene["credits"])]
    least = max([LIFT if curtain_moves and not falls else 0, walk if redrawn else 0, opening]
                + [t + 2 * walk + CARD for _, t in credits])
    turns = [("stage", setup, least)]
    keep = [p for p in prev["props"] if p in scene["props"]]
    new = [p for p in scene["props"] if p not in prev["props"]]
    zoom = scene["zoom"]
    new.sort(key=lambda p: p != zoom)  # the zoomed file first: the conductor brings it in for the crew
    subs, files = list(scene["cast"]), []
    for k, prop in enumerate(new):
        put = [prop, None, inf]
        shelf.append(put)
        slot = line_of(layout(keep + new[:k + 1], prop, scene["id"]), prop)
        bot = "main" if prop == zoom else subs[k % len(subs)] if subs else "main"
        files.append((bot, 0, leg, [(put_at(bot, prop, slot), name_of(prop)), (scene["cast"].get(bot, home), None)],
                      [(put, 1, 0, 1)]))
    # The crew the scene calls, before the terminal's last exchange: the conductor brings the
    # zoomed file in and it grows into its overlay with its journal row; then it calls each
    # sub-agent in turn, its card shown, which walks in beside it, takes its question or the code
    # to its slot, works there with the others, carries its report card back, its row filling the
    # zoom, and walks off; the conductor writes the zoom's other rows itself, after the reports.
    # After the terminal's last exchange a called crew's fix lands, flipping open rows to resolved,
    # and the zoom shrinks back into its line before the scene's other new files come in.
    zoomed = dict(line=line_of(layout(keep + new[:1], zoom, scene["id"]), zoom) if zoom in new else None, grow=inf, flip=inf, rows=[[r, inf] for r in scene["zoom_rows"]],
                  held=READ + (ZOOM + READ if scene["mirror"] else 0))
    crew, base = [], 0.0
    if zoom in new:
        files[0][4].append((zoomed, "grow", 0, 1))
        crew, base = [files.pop(0)], 2 * leg + ZOOM
    elif zoom:  # already in the tree: it grows out of its line as the conductor looks on
        zoomed["line"] = line_of(layout(keep, zoom, scene["id"]), zoom)
        crew, base = [("main", 0, ZOOM, [(home, None)], [(zoomed, "grow", 0, 0)])], ZOOM
    # a called Merger comes on only once the others' reports are in: it brings their finished work home
    merging = [c for c in calls if c.partition(":")[0] == "M"]
    done = 0
    for group in [g for g in ([c for c in calls if c not in merging], merging) if g]:
        for k, c in enumerate(group):
            beside = (home[0] + (-40 if calls[c][0] < home[0] else 40), home[1])
            called, report = base + k * (walk + leg), base + len(group) * (walk + leg) + WORK + k * (leg + READ)
            take = CHIPS.get(c) or CHIPS[c.partition(":")[0]]
            crew += [(c, called, walk, [(beside, None)], []), (c, 0, leg, [(calls[c], take)], []),
                     (c, 0, report - called - walk - leg, [(calls[c], take)], []),
                     (c, 0, leg, [(beside, CHIPS["report"])], [(zoomed["rows"][done + k + 1], 1, 0, 1)] if zoom else []),
                     (c, 0, walk, [(wing(look[c], c, label[c], calls[c]), None)], [])]
        base, done = base + len(group) * (walk + leg + leg + READ) + WORK, done + len(group)
    # the conductor writes the zoom's other rows itself, one by one, once the called crew's reports are in
    after = base + leg if calls else 0
    crew += [("main", after, READ, [(home, CHIPS["fix" if calls else "answer"])], [(row, 1, 0, 1)])
             for row in zoomed["rows"][1 + len(calls):]]
    crew = [("stage", crew, 0)] if crew else []
    second = scene["breaks"][-1] if len(scene["breaks"]) > 1 else None  # the crew goes on before the last exchange
    lines, n = scene["terminal"], len(scene["terminal"])
    fetch = (home[0], WORKSHOP_H - 2 if scene["drawing"] == "polished" else WORKSHOP_H - CHIP_DY)
    run = []
    for i in range(n):
        if i == second and crew:
            turns += [("terminal", run, 0)] * bool(run) + crew
            run, crew = [], []
        run.append(i)
        if i == n - 1 or (line_kinds[i] in HUMAN and line_kinds[i + 1] not in HUMAN):
            turns += [("terminal", run, 0), ("stage", [("main", 0, leg, [(fetch, None), (home, chip)], [])
                                                       for j, chip in typed(lines) if j in run], 0)]
            run = []
    turns += crew
    if zoom:  # the called crew's fix lands, and the zoom shrinks back before other files come in
        fix = bool(calls)
        turns.append(("stage", [("main", 0, leg if fix else 0, [(home, CHIPS["fix"] if fix else None)],
                                 [(zoomed, "flip", 0, 1)])], (leg if fix else 0) + zoomed["held"] + ZOOM))
    turns.append(("stage", files, 0))
    fall = dict(down=0.0)
    if falls:  # the curtain falls on the bow, the end card on it, and the conductor slips off behind it
        turns.append(("stage", [("main", LIFT, 0, [(scene["home"], None)], [(fall, "down", 0, 0)])], LIFT + END))
    pos, free, moves, cards = dict(start), {c: 0.0 for c in label}, {c: [] for c in label}, {}
    stage_t, term_t, starts, timed, clears = 0.0, 0.0, [0.0] * n, [], []
    for which, work, least in turns:
        if which == "terminal":
            t0 = term_t
            for i in work:
                if i in scene["breaks"]:  # a new exchange: the last is read, the screen clears
                    term_t += READ if i - 1 in work else 0
                    clears.append((term_t, i))
                    term_t += GAP
                starts[i] = term_t
                term_t += len(lines[i]) / TYPE if line_kinds[i] in HUMAN else LINE
            timed.append(("terminal", t0, term_t))
            continue
        end = stage_t + least
        for bot, delay, span, legs, marks in work:
            t, first = max(free[bot], stage_t + delay), len(moves[bot])
            for to, chip in legs:
                moves[bot].append([t, t + span, pos[bot], to, chip])
                t, pos[bot] = t + span, to
            for entry, field, i, at in marks:
                entry[field] = moves[bot][first + i][at]
            free[bot], end = t, max(end, t)
            if (bot in scene["cast"] and bot not in prev["cast"] or bot in calls) and bot not in cards:  # it walks in: its card
                cards[bot] = (moves[bot][first][0] + 0.5 * walk, moves[bot][first][0] + 0.5 * walk + CARD)
                end = max(end, cards[bot][1])
        timed.append(("stage", stage_t, end))
        stage_t = end
    timed = [x for x in timed if x[2] > x[1]]
    switches = sum(a != b for a, b in zip([half] + [h for h, _, _ in timed], [h for h, _, _ in timed]))
    work, switching = sum(b - a for _, a, b in timed), switches * (2 * HANDOVER + PAUSE)
    last = min(0.95 * dur, dur - 0.15)  # the end state stands by the last frame, at 10 fps too
    # a crowded scene: its turns faster, its switches at their pace unless a short scene can't hold them
    pace = 1.0 if switching <= last / 2 else min(1.0, last / (work + switching))
    rate = min(1.0, (last - switching * pace) / work) if work else 1.0
    f, now, segs, lit = 0.0, half, [], []
    for which, a, b in timed:
        if which != now:  # the switch: the active half greys out, then the other lights up and waits
            lit += [(f + HANDOVER * pace, None), (f + 2 * HANDOVER * pace, which)]
            f, now = f + (2 * HANDOVER + PAUSE) * pace, which
        segs.append((which, f, a, b))
        f += (b - a) * rate
    closed = lambda s: 1.0 if s["curtain"] == "closed" else 0.0
    return dict(start=start, moves=moves, label=label, shelf=shelf, new=set(new), active=active, look=look, zoom=zoomed,
                walk=walk, cards=cards, credits=credits, starts=starts, clears=clears, segs=segs, rate=rate, half=half,
                lit=lit, end_half=now, stage_end=stage_t, term_end=term_t,
                curtain=(closed(prev), closed(scene), fall["down"] - LIFT if falls else 0.0, LIFT))


def clock(take, half, t):
    """Where the half's own clock stands at film time t: it runs only in the half's turns."""
    out = 0.0
    for which, f, a, b in take["plan"]["segs"]:
        if which == half and t >= f:
            out = min(a + (t - f) / take["plan"]["rate"], b)
    return out


def lit(take, half, t):
    """Whether the half is the active one at film time t, or greyed out."""
    now = take["plan"]["half"]
    for at, which in take["plan"]["lit"]:
        if t >= at:
            now = which
    return now == half


def where(take, bot, t):
    """The bot's spot at time t, the chip in its hands, if any, and its step (0 or 1) as it walks."""
    pos = take["plan"]["start"][bot]
    for t0, t1, a, b, chip in take["plan"]["moves"][bot]:
        if t <= t0:  # a stopped clock at a turn's end shows no chip of the next turn's move yet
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


def text(d, pos, runs, font=FONT, cw=CW):
    """Draw (text, colour, bold) runs from pos on; bold is the text drawn twice, a pixel apart."""
    x, y = pos
    for run, colour, bold in runs:
        for dx in (0, 1) if bold else (0,):
            d.text((x + dx, y), run, font=font, fill=colour)
        x += len(run) * cw


def line_at(d, pos, line, kind, font=FONT, cw=CW, lh=LH):
    """A terminal line in its colours from pos on; a skill's on its filled badge."""
    if kind == "skill" and len(line) > 2:
        d.rectangle([pos[0] + 2 * cw - 3, pos[1], pos[0] + len(line) * cw + 2, pos[1] + lh - 1], fill=BADGE)
    text(d, pos, segments(line, kind), font, cw)


def chip(d, pos, label):
    """A carried file, or what the human typed in its terminal colours, its box at pos."""
    if label.startswith(("> ", "$ ")):
        x, y = pos
        d.rectangle([x, y - 1, x + box_w(label) - 1, y + LH], fill=TERM_BG, outline=DOT)
        line_at(d, (x + (box_w(label) - len(label) * CW) // 2, y), label, kinds([label])[0])
    else:
        box(d, pos, label, WHITE, INK, DOT)


def ellipsis(d, x, y, fill):
    """The tree's "…", one cell wide (the bitmap font holds Latin-1 only)."""
    for i in range(3):
        d.rectangle([x + 3 * i, y + LH - 5, x + 3 * i + 1, y + LH - 4], fill=fill)


def draw_tree(d, take, t):
    """The files on the set as `tree` prints them; the branch of the file last put down is open."""
    shelf, new = take["plan"]["shelf"], take["plan"]["new"]
    shown = [p for p, a, b in shelf if a <= t < b]
    active = max(((a, p) for p, a, _ in shelf if p in new and a <= t), default=(0, take["plan"]["active"]))[1]
    for row, (depth, rails, last, line, path) in enumerate(layout(shown, active, take["scene"]["id"])):
        x, y = tree_x(depth), TREE_Y + row * LH
        for level, goes_on in enumerate(rails[1:]):  # the rails of the levels above, in their connector columns
            if goes_on:
                d.line([(tree_x(level) + 3, y), (tree_x(level) + 3, y + LH - 1)], fill=DOT)
        if depth:  # the connector: ├── or └──
            cx = x - IND + 3
            d.line([(cx, y), (cx, y + LH // 2 if last else y + LH - 1)], fill=DOT)
            d.line([(cx, y + LH // 2), (x - 4, y + LH // 2)], fill=DOT)
        name = line.removesuffix(" …").removesuffix("…")
        text(d, (x, y), [(name, INK, path == active)])
        if line.endswith("…"):
            ellipsis(d, x + len(line[:-1]) * CW, y, DOT)


def draw_zoom(img, d, take, t):
    """The file zoom: grown out of its tree line into the overlay, its rows shown as they are
    handed in, an open row resolved once the fix lands; it shrinks back into its line."""
    z, name = take["plan"]["zoom"], name_of(take["scene"]["zoom"])
    shrink = z["flip"] + z["held"]
    if not z["grow"] <= t < shrink + ZOOM:
        return
    u = ease((t - z["grow"]) / ZOOM) if t < shrink else 1 - ease((t - shrink) / ZOOM)
    line = (*z["line"], z["line"][0] + len(name) * CW, z["line"][1] + LH)
    d.rectangle([round(lerp(a, b, u)) for a, b in zip(line, ZOOM_BOX)], fill=WHITE, outline=INK)
    if u < 1:
        return
    x, y = ZOOM_BOX[0] + 6, ZOOM_BOX[1] + 4
    text(d, (x, y), [(name, INK, True)])
    d.line([(x, y + LH + 1), (ZOOM_BOX[2] - 6, y + LH + 1)], fill=DOT)
    for k, (row, at) in enumerate(z["rows"]):
        if (z["grow"] + ZOOM if k == 0 else at) <= t:
            text(d, (x, y + (k + 1) * LH + 4), [(re.sub(r"\bopen$", "resolved", row) if t >= z["flip"] else row, INK, False)])
    if take["scene"]["mirror"] and t >= z["flip"]:  # the mirror: the zoom goes on into the GIF its last row embeds
        row = (x, y + len(z["rows"]) * LH + 4, x + len(z["rows"][-1][0]) * CW, y + (len(z["rows"]) + 1) * LH + 4)
        gif = mirror(tuple(take["scene"]["mirror"]))
        to = ((W - gif.width) // 2, (ZOOM_BOX[1] + ZOOM_BOX[3] - gif.height) // 2)
        u = ease((t - z["flip"]) / ZOOM)
        box_ = [round(lerp(a, b, u)) for a, b in zip(row, (*to, to[0] + gif.width, to[1] + gif.height))]
        img.paste(gif.resize((box_[2] - box_[0], box_[3] - box_[1]), Image.NEAREST), box_[:2])


def draw_badge(d, badge):
    """A model badge at the stage's top left: who reviews whose work."""
    d.rectangle([2, LH + 2, len(badge) * CW + 7, 2 * LH + 3], fill=BADGE)
    d.text((5, LH + 3), badge, font=FONT, fill=WHITE)


def draw_thought(d, beat, pos):
    """A beat the conductor at pos thinks, in a bubble up right of its head, kept in the frame."""
    image, marks = sprite("main")
    head = pos[1] - marks["feet"][1]
    w, h = len(beat) * CW + 8, LH + 6
    x, y = min(pos[0] + 14, W - 2 - w), max(head - h - 8, 2)
    for k, r in ((0, 1), (1, 2)):  # two small puffs from the head up to the bubble
        cx, cy = pos[0] + 6 + 4 * k, head - 2 - 4 * k
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=WHITE, outline=INK)
    d.rounded_rectangle([x, y, x + w - 1, y + h - 1], radius=4, fill=WHITE, outline=INK)
    d.text((x + 4, y + 3), beat, font=FONT, fill=DOT)


def card_size(bot):
    """A name card's width and height, and its role wrapped to its lines."""
    name, role_line = card(bot)
    lines = textwrap.wrap(role_line, 24)
    return max(len(x) for x in [name, *lines]) * CW + 8, (1 + len(lines)) * LH + 6, lines


def draw_card(d, bot, x, y):
    """A name card with its top left at (x, y), kept in the frame: its name in bold and its role."""
    w, h, lines = card_size(bot)
    x, y = min(max(x, 2), W - 2 - w), max(y, 2)
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=WHITE, outline=INK)
    text(d, (x + 4, y + 3), [(card(bot)[0], INK, True)])
    for i, line in enumerate(lines):
        text(d, (x + 4, y + 3 + (i + 1) * LH), [(line, DOT, False)])


def anchor(drawing, bot, label, pos, carrying):
    """Where a sub-agent's dotted line ends: its box's centre, or its sprite's head (the
    conductor's baton tip, or its head while its hands are full)."""
    if drawing == "animatic":
        return pos[0], pos[1] - LH // 2
    _, marks = sprite(bot, carry=carrying)
    mark = marks["tip"] if "tip" in marks else marks["top"]
    return pos[0] + mark[0] - marks["feet"][0], pos[1] + mark[1] - marks["feet"][1]


def draw_bot(img, d, drawing, bot, label, pos, carried, step):
    if drawing == "animatic":
        box(d, (pos[0] - box_w(label) // 2, pos[1] - LH), label, BOTS[bot.partition(":")[0]], WHITE)
        if carried:
            chip(d, chip_at(drawing, bot, label, pos, carried), carried)
        return
    pos = (pos[0], pos[1] - step)
    if carried:
        chip(d, chip_at(drawing, bot, label, pos, carried), carried)
    image, marks = sprite(bot, carry=bool(carried))
    img.paste(image, (pos[0] - marks["feet"][0], pos[1] - marks["feet"][1]), image)


def isometric_floor():
    """The stage's floor: two families of 1 px lines, at 30 and 150 degrees, every 22 rows."""
    img = Image.new("RGB", (W, WORKSHOP_H), FLOOR_BG)
    d, rise = ImageDraw.Draw(img), round((W - 1) * math.tan(math.radians(30)))
    for y in range(-rise, WORKSHOP_H + rise, 22):
        d.line([(0, y), (W - 1, y + rise)], fill=GRID)
        d.line([(0, y), (W - 1, y - rise)], fill=GRID)
    return img


FLOOR_IMG = isometric_floor()
BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]
DISSOLVE = Image.new("L", (W, WORKSHOP_H))
DISSOLVE.putdata([BAYER[y % 4][x % 4] for y in range(WORKSHOP_H) for x in range(W)])


def dissolve(img, old, new, u):
    """Draw the bot both ways on clear layers, then show new on a growing share of the pixels."""
    k = round(u * 16)
    show = DISSOLVE.point(lambda v: 255 if v < k else 0)
    for layer, mask in ((old, ImageChops.invert(show)), (new, show)):
        img.paste(layer, (0, 0), ImageChops.multiply(layer.getchannel("A"), mask))


def draw_presenter(d, name):
    """The opening's first card: a dark stage, the presenter's name and "presents" below it."""
    d.rectangle([0, 0, W - 1, WORKSHOP_H - 1], fill=DARK)
    y = WORKSHOP_H // 2 - TLH
    text(d, ((W - len(name) * TCW) // 2, y), [(name, TERM_FG, True)], TFONT, TCW)
    d.text(((W - len("presents") * CW) // 2, y + TLH + 8), "presents", font=FONT, fill=COLOURS["prompt"])


def big(img, pos, line, colour, band=None):
    """A title line at twice the terminal font's size, in bold; with band (x0, x1), only the
    part of it inside that band of columns."""
    mask = Image.new("L", (len(line) * TCW + 1, TLH))
    for dx in (0, 1):
        ImageDraw.Draw(mask).text((dx, 0), line, font=TFONT, fill=255)
    mask = mask.resize((2 * mask.width, 2 * TLH), Image.NEAREST)
    if band:
        cut = Image.new("L", mask.size)
        ImageDraw.Draw(cut).rectangle([band[0] - pos[0], 0, band[1] - pos[0], mask.height], fill=255)
        mask = ImageChops.multiply(mask, cut)
    img.paste(colour, (pos[0], pos[1], pos[0] + mask.width, pos[1] + mask.height), mask)


def draw_curtain(img, d, take, t):
    """The velvet curtain, closed over the whole workshop, its title on it large; it lifts or
    falls as a whole. Behind a presenter card it starts dark, then lights up with its title in
    quarter steps, and a light sweeps across the title. A falling curtain may carry the end card
    instead."""
    was, now, start, span = take["plan"]["curtain"]
    closed = lerp(was, now, ease((t - start) / span))
    if closed <= 0:
        return
    presenter = take["scene"]["presenter"] if now else ""
    if presenter and t < PRESENT:
        return draw_presenter(d, presenter)
    shade = min(1.0, math.floor((t - PRESENT) / TITLE_FADE * 4) / 4) if presenter else 1.0
    bottom = round(closed * (WORKSHOP_H + 10)) - 10  # the fringe goes out of sight too
    sweep = (t - PRESENT - TITLE_FADE) / (TITLE - TITLE_FADE) if presenter else 1.0
    card_ = take["scene"]["end_card"] if now else []
    draw_velvet(img, d, bottom, [] if card_ else take["scene"]["title"] if now else take["prev"]["title"], shade, sweep)
    top = bottom - WORKSHOP_H + (WORKSHOP_H - len(card_) * TLH) // 2
    for i, line in enumerate(card_):
        text(d, ((W - len(line) * TCW) // 2, top + i * TLH), [(line, GOLD, False)], TFONT, TCW)


@functools.cache
def mirror(title):
    """The film's GIF as the README embeds it: its first frame, the closed curtain with the
    film's title, at half size."""
    img = Image.new("RGB", (W, WORKSHOP_H))
    draw_velvet(img, ImageDraw.Draw(img), WORKSHOP_H, title)
    return img.resize((W // 2, WORKSHOP_H // 2), Image.NEAREST)


def draw_velvet(img, d, bottom, lines, shade=1.0, sweep=1.0):
    """The curtain down to bottom, its fringe and its title lines on it, large, lit by shade
    (from dark, 0, to lit, 1), a light sweeping across the title at sweep (0 to 1)."""
    lit_ = lambda c: tuple(round(lerp(k, v, shade)) for v, k in zip(c, DARK))
    for x in range(W if bottom > 0 else 0):  # (a line up to row -1 would still draw row 0)
        fold = x % 35
        d.line([(x, 0), (x, bottom - 1)], fill=lit_(CURTAIN[2] if fold < 5 else CURTAIN[0] if fold > 26 else CURTAIN[1]))
    d.rectangle([0, bottom, W - 1, bottom + 4], fill=lit_(GOLD))
    for x in range(0, W, 7):
        d.rectangle([x, bottom + 5, x + 3, bottom + 9], fill=lit_(GOLD_DARK))
    top = bottom - WORKSHOP_H // 2 - len(lines) * TLH
    for i, line in enumerate(lines):
        x, y = (W - 2 * len(line) * TCW) // 2, top + 2 * i * TLH
        big(img, (x + 3, y + 3), line, lit_(CURTAIN[0]))
        big(img, (x, y), line, lit_(GOLD))
        if 0 <= sweep < 1:
            at = round(lerp(-40, W, sweep))
            big(img, (x, y), line, SWEEP, (at, at + 40))


def draw_credits(img, d, take, t):
    """The cast passes in front of the closed curtain one by one, full size, like a film's
    "starring" credits: in from the left, a stop mid-stage with its card beside it, off right."""
    walk = take["plan"]["walk"]
    for bot, t0 in take["plan"]["credits"]:
        u = t - t0
        if not 0 < u < 2 * walk + CARD:
            continue
        image, marks = sprites.sprite(role(bot))
        x = round(lerp(-image.width, W // 2, ease(u / walk)) if u < walk else
                  lerp(W // 2, W + image.width, ease((u - walk - CARD) / walk)))
        img.paste(image, (x - marks["feet"][0], CREDIT_Y - marks["feet"][1]), image)
        if walk <= u < walk + CARD:
            _, h, _ = card_size(bot)
            draw_card(d, bot, x + image.width // 2 + 10, CREDIT_Y - (image.height + h) // 2)


def draw_workshop(img, d, take, t):
    """The stage at stage time t."""
    scene, plan_ = take["scene"], take["plan"]
    img.paste(FLOOR_IMG)
    if scene["drawing"] == "animatic":
        d.text((W - 1 - len(scene["id"]) * CW, 1), scene["id"], font=FONT, fill=DOT)
        if scene["beats"]:  # in-between beats: captioned placeholders, one after another as the stage works
            k = int(t / plan_["stage_end"] * len(scene["beats"])) if plan_["stage_end"] else 0
            d.text((1, 1), f"~ {scene['beats'][min(k, len(scene['beats']) - 1)]} ~", font=FONT, fill=DOT)
    draw_tree(d, take, t)
    if scene["zoom"]:
        draw_zoom(img, d, take, t)
    on = [m for c in scene["calls"] for m in plan_["moves"][c]]
    if scene["badge"] and min(m[0] for m in on) < t < max(m[1] for m in on):  # while the reviewers are on
        draw_badge(d, scene["badge"])
    bots = {c: where(take, c, t) for c in plan_["label"]}
    label, look = plan_["label"], plan_["look"]
    conductor, held, _ = bots["main"]
    for c, (pos, carried, _) in bots.items():  # sub-agents in the frame hang on their dotted line
        if c != "main" and -half_width(look[c], c, label[c]) < pos[0] < W + half_width(look[c], c, label[c]):
            dotted(d, anchor(look[c], "main", "main", conductor, bool(held)), anchor(look[c], c, label[c], pos, bool(carried)))
    changing = take["prev"]["drawing"] != scene["drawing"] and t < plan_["walk"]
    for c, (pos, carried, step) in bots.items():
        if changing and c in take["prev"]["cast"] | {"main": 0} and look[c] == scene["drawing"]:
            old, new = (Image.new("RGBA", (W, WORKSHOP_H)) for _ in range(2))
            for layer, drawing in ((old, take["prev"]["drawing"]), (new, scene["drawing"])):
                draw_bot(layer, ImageDraw.Draw(layer), drawing, c, label[c], pos, carried, step)
            dissolve(img, old, new, ease(t / plan_["walk"]))
        else:
            draw_bot(img, d, look[c], c, label[c], pos, carried, step)
    k = int(t / plan_["stage_end"] * len(scene["beats"])) if 0 < t < plan_["stage_end"] else None
    if scene["drawing"] == "polished" and not scene["calls"] and scene["beats"] and k is not None and not held:
        draw_thought(d, scene["beats"][k], conductor)  # polished, the beats are what the conductor thinks
    for c, (shown, until) in plan_["cards"].items():
        if shown <= t < until:
            pos = bots[c][0]
            w, h, _ = card_size(c)
            top = pos[1] - (LH + 1 if look[c] == "animatic" else sprite(c)[1]["feet"][1])
            draw_card(d, c, pos[0] - w // 2, top - h - 4)
    draw_curtain(img, d, take, t)
    draw_credits(img, d, take, t)


def draw_band(d, scene, shown=1.0):
    """The caption band as a book's chapter title, bold, over the short phase description;
    shown is how far it has faded in (1: fully)."""
    d.rectangle([0, 0, W - 1, BAND_H - 1], fill=BAND)
    ink = lambda c: tuple(round(lerp(b, i, shown)) for i, b in zip(c, BAND))
    chapter, lines = scene["chapter"], scene["caption"]
    top = (BAND_H - (TLH if chapter else 0) - len(lines) * LH) // 2
    if chapter:
        text(d, ((W - len(chapter) * TCW) // 2, top), [(chapter, ink(INK), True)], TFONT, TCW)
        top += TLH
    for i, line in enumerate(lines):
        d.text(((W - len(line) * CW) // 2, top + i * LH), line, font=FONT, fill=ink(DOT))


def draw_caption(d, take, t, fade=FADE):
    """The previous caption fades out, then the scene's fades in, in quarter steps."""
    if take["prev"] is take["scene"] or t >= fade:
        return draw_band(d, take["scene"])
    half = fade / 2
    old = t < half
    u = math.floor((t if old else t - half) / half * 4) / 4
    draw_band(d, take["prev"] if old else take["scene"], 1 - u if old else u)


def draw_terminal(d, take, t, typing):
    """One shell session at terminal time t, as a dialogue: one exchange at a time, each turn
    under its speaker's label; the screen clears as the next exchange starts."""
    d.rectangle([0, TERM_Y, W - 1, H - 1], fill=TERM_BG)
    lines, starts, line_kinds, clears = take["scene"]["terminal"], take["plan"]["starts"], take["kinds"], take["plan"]["clears"]
    shown = take["history"]
    for k, (at, first) in enumerate(clears):
        if t <= at:
            break
        end = clears[k + 1][1] if k + 1 < len(clears) else len(lines)
        shown = [(line[: 2 + int((t - starts[i]) * TYPE)] if typing and line_kinds[i] in HUMAN else line, line_kinds[i])
                 for i, line in enumerate(lines[first:end], first) if t > starts[i]]
    shown = dialogue(shown)
    for row, (line, kind) in enumerate(shown):
        line_at(d, (1, TERM_Y + row * TLH), line, kind, HFONT if kind in (*HUMAN, "you") else TFONT, TCW, TLH)
    cursor = (1 + len(shown[-1][0]) * TCW, TERM_Y + (len(shown) - 1) * TLH) if shown else (1, TERM_Y)
    if int((take["term0"] + t) * 2) % 2 == 0 and cursor[0] + TCW <= W:
        d.rectangle([cursor[0], cursor[1], cursor[0] + TCW - 2, cursor[1] + TLH - 1], fill=TERM_FG)


def grey(part):
    """A half greyed out: in greys, at a third of its brightness, in steps of 4 (the GIF's
    palette lookup tells colours apart only 4 levels a channel apart)."""
    return part.convert("L").point(lambda v: v // 3 & ~3).convert("RGB")


def frame(take, t, mode):
    """The frame at film time t: the caption band, the stage and the terminal, each half at its
    own clock, the inactive one greyed out."""
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    stage = Image.new("RGB", (W, WORKSHOP_H))
    draw_workshop(stage, ImageDraw.Draw(stage), take, clock(take, "stage", t))
    img.paste(stage if lit(take, "stage", t) else grey(stage), (0, WORKSHOP_Y))
    draw_caption(d, take, t)
    draw_terminal(d, take, clock(take, "terminal", t), MODES[mode]["typing"])
    if not lit(take, "terminal", t):
        img.paste(grey(img.crop((0, TERM_Y, W, H))), (0, TERM_Y))
    return img


def takes(scenes):
    """The film as one take: each scene starts from the previous scene's end state (the first
    from its own, the stage active), with the exchange left on the terminal, the file worked on
    last, the half active and the terminal time so far. All planned before a frame is drawn, so
    a scene that can't be staged fails before anything is written."""
    out, history, prev, active, half, term0 = [], [], scenes[0], None, "stage", 0.0
    for scene in scenes:
        line_kinds = kinds(scene["terminal"], history[-1][1] if history else "output")
        take = dict(scene=scene, prev=prev, history=history, kinds=line_kinds,
                    plan=plan(scene, prev, active, half, line_kinds), term0=term0)
        out.append(take)
        if scene["breaks"]:
            last = scene["breaks"][-1]
            history = list(zip(scene["terminal"][last:], line_kinds[last:]))
        put = [(a, p) for p, a, _ in take["plan"]["shelf"] if p in take["plan"]["new"]]
        prev, active = scene, max(put)[1] if put else active
        half, term0 = take["plan"]["end_half"], term0 + take["plan"]["term_end"]
    return out


def frames(scenes, mode):
    """Every frame in order; while nothing moves (both clocks stand, no switch, no fade), the
    same image again."""
    fps = MODES[mode]["fps"]
    for take in takes(scenes):
        state = img = None
        for i in range(round(take["scene"]["video"] * fps)):
            t = i / fps
            now = [min(t, FADE)] + [f(take, half, t) for f in (clock, lit) for half in ("stage", "terminal")]
            if now != state:
                state, img = now, frame(take, t, mode)
            yield img


# ---------- outputs ----------
def write_gif(scenes, out):
    m = MODES["preview"]
    runs = []  # [native frame, frame count]: identical frames in a row are stored once
    for f in frames(scenes, "preview"):
        if runs and (runs[-1][0] is f or runs[-1][0].tobytes() == f.tobytes()):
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
    mode.add_argument("--preview", action="store_true", help="native 540x675 GIF at 10 fps")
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
        write_gif(scenes, out / "movie.gif")  # the README's GIF: the whole film, as the preview draws it


if __name__ == "__main__":
    main()
