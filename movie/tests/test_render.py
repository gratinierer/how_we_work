#!/usr/bin/env -S uv run --locked --no-python-downloads --script
# /// script
# requires-python = "==3.14.*"
# dependencies = [
#     "pillow==12.0.0",
#     "imageio-ffmpeg==0.6.0",
# ]
# ///
"""Tests for the movie's render command, driven only through its outputs.

Run from anywhere:  uv run --locked --no-python-downloads movie/tests/test_render.py
"""
import json
import os
import pathlib
import subprocess
import tempfile
import tomllib
import unittest

import imageio_ffmpeg
from PIL import Image, ImageChops, ImageStat

HERE = pathlib.Path(__file__).resolve().parent
MOVIE = HERE.parent
FIXTURES = HERE / "fixtures"

# Fixture durations in seconds (fixtures/scenes.toml): A 1, B 2, C 1.
W, H, BAND_H, WORKSHOP_H, TERM_Y = 540, 675, 65, 350, 415
# On one stage a boundary frame differs from the one before only by what moves on: bots' first
# steps, the scene id, a beat label, the cursor: at most 0.6 % of the 540x675 canvas on the
# fixtures (0.2 % on the real film), while two scenes' end states differ by 1.1 % or more (2.7 %
# on the real film). 0.8 % sits between the two.
CUT = 0.008


def run_render(out, *args, scenes=FIXTURES / "scenes.toml", values=FIXTURES / "values.toml",
               identity=FIXTURES / "identity.toml"):
    env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"}
    cmd = ["uv", "run", "--quiet", "--locked", "--no-python-downloads", str(MOVIE / "render.py"),
           "--scenes", str(scenes), "--values", str(values), "--out", str(out),
           "--scrub-identity", str(identity), *args]
    return subprocess.run(cmd, capture_output=True, text=True, env=env)


def render(out, *args, **files):
    done = run_render(out, *args, **files)
    if done.returncode != 0:
        raise AssertionError(f"render failed ({done.returncode}):\n{done.stdout}\n{done.stderr}")


def gif_frames(path):
    """The GIF's logical frame count at its frame duration, its size, and its frames as RGB."""
    with Image.open(path) as im:
        size, total_ms, frames = im.size, 0, []
        for i in range(im.n_frames):
            im.seek(i)
            total_ms += im.info["duration"]
            frames.append(im.convert("RGB"))
    return size, total_ms, frames


def film(path):
    """The preview GIF as its logical 10 fps frames (a stored frame repeats for its duration)."""
    with Image.open(path) as im:
        out = []
        for i in range(im.n_frames):
            im.seek(i)
            out += [im.convert("RGB")] * (im.info["duration"] // 100)
    return out


def scene_ends(scenes):
    """The index of each scene's last frame in the preview."""
    ends, n = [], 0
    for scene in tomllib.loads(pathlib.Path(scenes).read_text())["scene"]:
        n += round(scene["video"] * 10)
        ends.append(n - 1)
    return ends


def changed(a, b):
    """The fraction of the canvas's pixels that differ between two frames."""
    return ImageChops.difference(a, b).convert("L").point(lambda v: 255 if v else 0).histogram()[255] / (W * H)


def reordered(directory):
    """The fixture film with its scenes reordered C, A, B: a block move in the scene file."""
    path = pathlib.Path(directory) / "reordered.toml"
    blocks = (FIXTURES / "scenes.toml").read_text().split("[[scene]]")
    path.write_text("[[scene]]".join([blocks[0], blocks[3], blocks[1], blocks[2]]))
    return path


def mp4_frames(path):
    """The MP4's metadata and its decoded frames as raw bytes."""
    reader = imageio_ffmpeg.read_frames(str(path))
    try:
        return next(reader), list(reader)
    finally:
        reader.close()


def same(a, b):
    return a.size == b.size and ImageChops.difference(a, b).getbbox() is None


class PreviewMode(unittest.TestCase):
    def test_preview_is_a_native_gif_at_10_fps_over_the_video_durations(self):
        with tempfile.TemporaryDirectory() as out:
            render(out, "--preview")
            size, total_ms, _ = gif_frames(pathlib.Path(out) / "preview.gif")
        self.assertEqual(size, (540, 675))
        self.assertEqual(total_ms // 100, (1 + 2 + 1) * 10)


class FullMode(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.out = pathlib.Path(cls.tmp.name)
        render(cls.out)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_video_is_1080x1350_at_30_fps_over_the_video_durations(self):
        meta, video = mp4_frames(self.out / "movie.mp4")
        self.assertEqual(meta["size"], (1080, 1350))
        self.assertEqual(meta["fps"], 30)
        self.assertEqual(len(video), (1 + 2 + 1) * 30)

    def test_the_full_render_makes_the_gif_beside_the_mp4(self):
        self.assertEqual(sorted(p.name for p in self.out.iterdir()), ["movie.gif", "movie.mp4"])

    def test_gif_is_native_at_10_fps_over_the_video_durations(self):
        size, total_ms, _ = gif_frames(self.out / "movie.gif")
        self.assertEqual(size, (540, 675))
        self.assertEqual(total_ms // 100, (1 + 2 + 1) * 10)

    def test_gif_is_the_whole_film_as_the_preview_shows_it(self):
        with tempfile.TemporaryDirectory() as out:
            render(out, "--preview")
            preview = film(pathlib.Path(out) / "preview.gif")
        gif = film(self.out / "movie.gif")
        self.assertEqual(len(gif), len(preview))
        self.assertTrue(all(same(a, b) for a, b in zip(gif, preview)))


class SceneFilter(unittest.TestCase):
    def test_renders_only_the_named_scenes(self):
        with tempfile.TemporaryDirectory() as out:
            render(out, "--preview", "--scene", "B")
            _, only_b, _ = gif_frames(pathlib.Path(out) / "preview.gif")
            render(out, "--preview", "--scene", "A", "--scene", "C")
            _, a_and_c, _ = gif_frames(pathlib.Path(out) / "preview.gif")
        self.assertEqual(only_b // 100, 2 * 10)
        self.assertEqual(a_and_c // 100, (1 + 1) * 10)

    def test_an_unknown_scene_fails(self):
        with tempfile.TemporaryDirectory() as out, self.assertRaises(AssertionError):
            render(out, "--preview", "--scene", "Z")


class ContactSheet(unittest.TestCase):
    def test_one_tile_per_scene_in_scene_file_order_showing_its_last_frame(self):
        with tempfile.TemporaryDirectory() as out:
            scenes = reordered(out)
            render(out, "--contact-sheet", scenes=scenes)
            render(out, "--preview", scenes=scenes)
            sheet = Image.open(pathlib.Path(out) / "contact-sheet.png").convert("RGB")
            frames = film(pathlib.Path(out) / "preview.gif")
            self.assertEqual(sheet.size, (3 * W, H))
            for k, end in enumerate(scene_ends(scenes)):
                tile = sheet.crop((k * W, 0, (k + 1) * W, H))
                self.assertTrue(same(tile, frames[end]), ["C", "A", "B"][k])


class Layout(unittest.TestCase):
    """Every mode stacks the caption band on top, then the workshop, then the terminal, in the
    proportions 26/140/104 of 270: 65/350/260 rows of the native 540x675 canvas."""

    BANDS = {"caption": (0, 65), "chapter": (0, 65), "props": (65, 415), "terminal": (415, 675)}

    def last_frames(self, out, field, value, video=False):
        """Scene A's last frame in each mode, as (mode, scale, image), with one field changed."""
        path = pathlib.Path(out) / f"{field}.toml"
        one_scene(path, **{"cast": (), "terminal": "Ready."} | {field: value})  # typing nothing: the same half ends active
        mode_out = pathlib.Path(out) / field
        render(mode_out, "--preview", "--scene", "A", scenes=path)
        render(mode_out, "--contact-sheet", "--scene", "A", scenes=path)
        frames = [("preview", 1, film(mode_out / "preview.gif")[-1]),
                  ("contact sheet", 1, Image.open(mode_out / "contact-sheet.png").convert("RGB"))]
        if video:  # an MP4 is slow to encode: the caption alone shows its bands are the same
            render(mode_out, "--scene", "A", scenes=path)
            frames.append(("video", 2, Image.frombytes("RGB", (2 * W, 2 * H), mp4_frames(mode_out / "movie.mp4")[1][-1])))
        return frames

    def test_each_part_changes_only_its_own_band_in_every_mode(self):
        with tempfile.TemporaryDirectory() as out:
            base = self.last_frames(out, "caption", "A plain caption.", video=True)
            for field, value in (("caption", "Another caption here."), ("chapter", "Chapter 2 \u00b7 Scope"),
                                 ("props", ("spec.md",)),
                                 ("terminal", "Something else.")):
                for (mode, scale, a), (_, _, b) in zip(base, self.last_frames(out, field, value, field == "caption")):
                    with self.subTest(field=field, mode=mode):
                        box = ImageChops.difference(a, b).convert("L").point(lambda v: 255 if v > 40 else 0).getbbox()
                        top, bottom = self.BANDS[field]
                        self.assertIsNotNone(box, "the change shows")
                        self.assertGreaterEqual(box[1], top * scale)
                        self.assertLessEqual(box[3], bottom * scale)

    def test_the_bands_meet_at_rows_65_and_415(self):
        with tempfile.TemporaryDirectory() as out:
            for mode, _, frame in self.last_frames(out, "caption", "A plain caption.")[:2]:
                edge = [frame.getpixel((0, y)) for y in range(H)]  # the left edge: no text reaches it
                with self.subTest(mode=mode):
                    self.assertEqual(len(set(edge[:65])), 1, "the band is one colour")
                    self.assertEqual(len(set(edge[415:])), 1, "the terminal is one colour")
                    self.assertFalse({edge[0], edge[415]} & set(edge[65:415]), "the workshop is neither")


def luminance(colour):
    """WCAG relative luminance of an sRGB colour."""
    lin = [(c / 255 / 12.92) if c <= 10 else ((c / 255 + 0.055) / 1.055) ** 2.4 for c in colour]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast(a, b):
    hi, lo = sorted((luminance(a), luminance(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


class Floor(unittest.TestCase):
    """The stage is a light floor with a 30-degree isometric grid (mock-up H), the set legible on it."""

    def last(self, out, **scene):
        path = pathlib.Path(out) / "floor.toml"
        one_scene(path, cast=(), **scene)
        render(out, "--preview", "--scene", "A", scenes=path)
        return film(pathlib.Path(out) / "preview.gif")[-1]

    def test_the_floor_is_light_with_a_grid_at_30_degrees(self):
        with tempfile.TemporaryDirectory() as out:
            floor = self.last(out, props=()).crop((0, BAND_H + 180, W, TERM_Y - 10))  # below the conductor
        counts = sorted(floor.getcolors(), reverse=True)
        (n_floor, colour), (n_grid, grid) = counts[:2]
        self.assertEqual(n_floor + n_grid, floor.width * floor.height, "only the floor and its grid lines")
        self.assertGreater(luminance(colour), 0.7, "a light floor")
        self.assertTrue(0.03 < n_grid / (n_floor + n_grid) < 0.3, "a grid, not a fill")
        px = floor.load()
        lines = {(x, y) for x in range(floor.width) for y in range(floor.height) if px[x, y] == grid}
        # 30 px along a 30-degree line is (26, +-15): a grid pixel goes on along one of its two lines
        inner = [(x, y) for x, y in lines if x + 27 < floor.width and 16 <= y < floor.height - 16]
        on = [p for p in inner if any((p[0] + 26 + dx, p[1] + s * 15 + dy) in lines
                                      for s in (1, -1) for dx in (-1, 0, 1) for dy in (-1, 0, 1))]
        self.assertGreater(len(on), 0.95 * len(inner))
        self.assertFalse(all((x + 22, y) in lines for x, y in inner), "not upright stripes")

    def test_the_file_tree_reads_on_the_floor_and_its_grid(self):
        with tempfile.TemporaryDirectory() as out:
            frame = self.last(out, props=("story.md",))
        tree = frame.crop((0, BAND_H + 172, 8 * 8 + 8, BAND_H + 188))
        ink = min((c for _, c in tree.getcolors()), key=luminance)
        floor = frame.crop((0, BAND_H + 220, W, TERM_Y - 10))  # empty floor below the tree
        for _, ground in floor.getcolors():
            self.assertGreaterEqual(contrast(ink, ground), 4.5)


class NoCut:
    def assertNoCut(self, frames, ends):
        for end in ends[:-1]:
            with self.subTest(boundary=end):
                self.assertLess(changed(frames[end], frames[end + 1]), CUT)
        for a, b in zip(ends, ends[1:]):  # not vacuous: the stage does change from scene to scene
            self.assertGreater(changed(frames[a], frames[b]), CUT)


class OneTake(NoCut, unittest.TestCase):
    """The film is one take on one stage: no frame cuts, and every scene goes on from the last."""

    def test_no_scene_boundary_is_a_cut_also_after_reordering_the_scenes(self):
        with tempfile.TemporaryDirectory() as out:
            for scenes in (FIXTURES / "scenes.toml", reordered(out)):
                render(out, "--preview", scenes=scenes)
                self.assertNoCut(film(pathlib.Path(out) / "preview.gif"), scene_ends(scenes))

    def test_the_first_scenes_end_state_is_on_stage_from_the_first_frame(self):
        with tempfile.TemporaryDirectory() as out:
            render(out, "--preview")
            frames = film(pathlib.Path(out) / "preview.gif")
        stage = (0, BAND_H, W, TERM_Y - 12)  # the workshop above its bottom line
        self.assertTrue(same(frames[0].crop(stage), frames[scene_ends(FIXTURES / "scenes.toml")[0]].crop(stage)))

    def test_the_next_scenes_exchange_clears_the_terminal(self):
        with tempfile.TemporaryDirectory() as out:
            render(out, "--preview")
            frames = film(pathlib.Path(out) / "preview.gif")
        a_end = terminal(frames[scene_ends(FIXTURES / "scenes.toml")[0]])
        self.assertFalse(blank(a_end), "scene A's exchange is drawn")
        self.assertFalse(same(terminal(frames[-1]), a_end), "and gone once a later scene speaks")


def variant(directory, name, *edits, scenes=FIXTURES / "opening.toml"):
    """A copy of a fixture scene file with text replaced: (old, new) pairs."""
    text = pathlib.Path(scenes).read_text()
    for old, new in edits:
        assert old in text, old
        text = text.replace(old, new)
    path = pathlib.Path(directory) / name
    path.write_text(text)
    return path


def workshop(frame):
    return frame.crop((0, BAND_H, W, TERM_Y))


def brightness_of(part):
    return ImageStat.Stat(part.convert("L")).mean[0]


class Opening(NoCut, unittest.TestCase):
    """The film opens on a closed curtain; the cast introduces itself in front of it one by one,
    the curtain lifts on an empty stage, the conductor walks on, and the polished opening hands
    over to the animatic."""

    def frames(self, out, scenes, *args):
        render(out, "--preview", *args, scenes=scenes)
        return film(pathlib.Path(out) / "preview.gif")

    def test_the_film_opens_on_a_dark_stage_with_the_presenter_card_then_the_title(self):
        opening = FIXTURES / "opening.toml"
        with tempfile.TemporaryDirectory() as out:
            shown = self.frames(out, opening, "--scene", "O0")
            other = self.frames(out, variant(out, "other.toml", ('presenter = "{opening.presenter}"',
                                                                 'presenter = "Another Studio"')), "--scene", "O0")
            bare = self.frames(out, variant(out, "bare.toml", ('presenter = "{opening.presenter}"\n', ""),
                                            ('credits = ["main", "R:std", "I:impl"]', "credits = []")), "--scene", "O0")
        card = workshop(shown[0])
        self.assertLess(brightness_of(card), 40, "a dark stage")
        self.assertFalse(blank(card), "with the presenter card on it")
        self.assertFalse(same(card, workshop(other[0])), "naming the presenter")
        curtain = workshop(bare[-1])
        lit_up = [k for k, f in enumerate(shown) if same(workshop(f), curtain)]
        self.assertTrue(lit_up, "then the curtain with its title")
        between = shown[1:lit_up[0]]
        self.assertTrue(any(not same(workshop(f), card) and brightness_of(workshop(f)) > brightness_of(card)
                            for f in between), "the title fades in over the curtain")

    def test_the_opening_hands_over_to_the_animatic_without_a_cut(self):
        opening = FIXTURES / "opening.toml"
        with tempfile.TemporaryDirectory() as out:
            self.assertNoCut(self.frames(out, opening), scene_ends(opening))

    def test_a_closed_curtain_hides_the_stage_and_carries_the_title(self):
        with tempfile.TemporaryDirectory() as out:
            closed = self.frames(out, FIXTURES / "opening.toml", "--scene", "O0")
            behind = self.frames(out, variant(out, "behind.toml", ('cast = []\nprops = []',
                                                                   'cast = ["M:merge"]\nprops = ["frame"]')),
                                 "--scene", "O0")
            titled = self.frames(out, variant(out, "titled.toml", ("A fixture film", "Another title")),
                                 "--scene", "O0")
        self.assertTrue(same(workshop(closed[-1]), workshop(behind[-1])), "the curtain hides the stage")
        self.assertFalse(same(workshop(closed[-1]), workshop(titled[-1])), "the curtain shows the title")

    def test_the_cast_steps_in_front_of_the_closed_curtain_one_by_one_and_off_again(self):
        credits = 'credits = ["main", "R:std", "I:impl"]'
        with tempfile.TemporaryDirectory() as out:
            shown = self.frames(out, FIXTURES / "opening.toml", "--scene", "O0")
            bare = self.frames(out, variant(out, "bare.toml", (credits, "credits = []")), "--scene", "O0")
            other = self.frames(out, variant(out, "other.toml", (credits, 'credits = ["main", "M:merge", "I:impl"]')),
                                "--scene", "O0")
        curtain = workshop(bare[-1])
        on = [k for k, f in enumerate(shown) if not same(workshop(f), curtain)]
        self.assertTrue(on, "the credits show in front of the curtain")
        self.assertTrue(same(workshop(shown[-1]), curtain), "and leave it bare by the scene's end")
        self.assertTrue(any(not same(workshop(a), workshop(b)) for a, b in zip(shown, other)), "each its own bot")

    def test_the_curtain_lifts_on_an_empty_stage_then_the_conductor_walks_on(self):
        opening = FIXTURES / "opening.toml"
        with tempfile.TemporaryDirectory() as out:
            frames = self.frames(out, opening)
            bare = self.frames(out, variant(out, "bare.toml", ('credits = ["main", "R:std", "I:impl"]', "credits = []")))
        o0, o1 = scene_ends(opening)[:2]
        floor_only = [k for k in range(o0 + 1, o1 + 1) if len(workshop(frames[k]).getcolors()) == 2]
        self.assertTrue(floor_only, "the curtain is up and nothing stands on the stage")
        self.assertGreater(len(workshop(frames[o1]).getcolors()), 2, "the conductor is on by the end")
        self.assertTrue(all(same(a, b) for a, b in zip(frames[o0 + 1:], bare[o0 + 1:])), "the credits leave no trace")


class Climax(unittest.TestCase):
    """The review climax: the conductor calls each reviewer in turn, and code-review.md grows out
    of the file tree into an overlay that fills a row per report card, then shrinks back."""

    REVIEW = FIXTURES / "review.toml"

    def frames(self, out, scenes=REVIEW):
        """The climax scene's stages, from its first frame to its last."""
        render(out, "--preview", scenes=scenes)
        first, last = scene_ends(scenes)[:2]
        return [workshop(f) for f in film(pathlib.Path(out) / "preview.gif")[first + 1:last + 1]]

    @staticmethod
    def paper(stage):
        """The share of the file tree's area covered by the zoom's white paper."""
        tree = stage.crop((0, 172, W, WORKSHOP_H))
        return sum(n for n, c in tree.getcolors() if c == (255, 255, 255)) / (tree.width * tree.height)

    def test_the_reviewers_are_called_one_by_one(self):
        called = 'called = ["R:std", "R:spec", "R:sec"]'
        with tempfile.TemporaryDirectory() as out:
            base = self.frames(out)
            first = self.frames(out, variant(out, "first.toml", (called, 'called = ["I:m", "R:spec", "R:sec"]'),
                                             scenes=self.REVIEW))
            last = self.frames(out, variant(out, "last.toml", (called, 'called = ["R:std", "R:spec", "I:m"]'),
                                            scenes=self.REVIEW))
        differs = lambda other: next(k for k, (a, b) in enumerate(zip(base, other)) if not same(a, b))
        self.assertLess(differs(first) + 20, differs(last), "the third enters well after the first")

    def test_a_called_merger_comes_on_only_once_the_others_reports_are_in(self):
        called = 'called = ["R:std", "R:spec", "R:sec"]'
        alone = (called, 'called = ["R:std"]')  # the reviewer stands where it would beside the Merger
        with tempfile.TemporaryDirectory() as out:
            base = self.frames(out, variant(out, "alone.toml", alone, scenes=self.REVIEW))
            merged = self.frames(out, variant(out, "merged.toml", (called, 'called = ["R:std", "M:m"]'),
                                              scenes=self.REVIEW))
            marked = self.frames(out, variant(out, "marked.toml", alone, ("Standards: no", "Standards: zero"),
                                              scenes=self.REVIEW))
        differs = lambda other: next(k for k, (a, b) in enumerate(zip(base, other)) if not same(a, b))
        self.assertGreater(differs(merged), differs(marked), "the Merger comes on once the reviewer's row is in")

    def test_the_reviewers_walk_off_once_their_reports_are_back(self):
        with tempfile.TemporaryDirectory() as out:
            base = self.frames(out)
            none = self.frames(out, variant(out, "none.toml", ('called = ["R:std", "R:spec", "R:sec"]', "called = []"),
                                            ('zoom = "code-review.md"', ""), ('badge = "Sonnet reviews Opus\'s code"', ""),
                                            scenes=self.REVIEW))
        self.assertTrue(same(base[-1], none[-1]), "the stage is as it would be without them")

    def test_the_file_zoom_grows_fills_and_shrinks_back(self):
        with tempfile.TemporaryDirectory() as out:
            stages = self.frames(out)
        cover = [self.paper(s) for s in stages]
        opened = [k for k, c in enumerate(cover) if c > 0.6]
        self.assertTrue(opened, "an overlay over the tree")
        self.assertLess(cover[0], 0.1, "not there as the scene starts")
        self.assertLess(cover[-1], 0.1, "and gone by its end")
        self.assertTrue(any(0.01 < c < 0.6 for c in cover[:opened[0]]), "it grows")
        self.assertTrue(any(0.01 < c < 0.6 for c in cover[opened[-1]:]), "and shrinks back")
        shown = {stages[k].crop((0, 172, W, WORKSHOP_H)).tobytes() for k in opened}
        self.assertGreaterEqual(len(shown), 5, "the journal row, a row per card, the status flip")

    def test_the_open_finding_flips_to_resolved_when_the_fix_lands(self):
        with tempfile.TemporaryDirectory() as out:
            flips = self.frames(out)
            resolved = self.frames(out, variant(out, "resolved.toml", ("missing open", "missing resolved"),
                                                scenes=self.REVIEW))
        opened = [k for k, s in enumerate(flips) if self.paper(s) > 0.6]
        self.assertFalse(all(same(flips[k], resolved[k]) for k in opened), "open at first")
        self.assertTrue(same(flips[opened[-1]], resolved[opened[-1]]), "resolved before it shrinks")

    def test_one_called_reviewer_hands_in_its_row_then_the_conductor_writes_the_rest(self):
        with tempfile.TemporaryDirectory() as out:
            stages = self.frames(out, variant(out, "plan.toml", ('called = ["R:std", "R:spec", "R:sec"]',
                                                                 'called = ["R:plan"]'), scenes=self.REVIEW))
            none = self.frames(out, variant(out, "none.toml", ('called = ["R:std", "R:spec", "R:sec"]',
                                                               'called = ["R:plan"]'),
                                            ('"Standards: no findings", ', ""), scenes=self.REVIEW))
        opened = [k for k, s in enumerate(stages) if self.paper(s) > 0.6]
        shown = [stages[k].crop((0, 172, W, WORKSHOP_H)).tobytes() for k in opened]
        rows = [a for k, a in enumerate(shown) if k == 0 or a != shown[k - 1]]
        self.assertGreaterEqual(len(set(rows)), 5, "the journal row, the reviewer's row, two more, the flip")
        self.assertTrue(same(stages[-1], none[-1]), "the reviewer is gone and the zoom shrunk by the end")

    def test_the_model_badge_shows(self):
        with tempfile.TemporaryDirectory() as out:
            base = self.frames(out)
            other = self.frames(out, variant(out, "badge.toml", ("Sonnet reviews", "Haiku reviews"),
                                             scenes=self.REVIEW))
        self.assertFalse(all(same(a, b) for a, b in zip(base, other)), "while the reviewers are on")


class EarlyScenes(unittest.TestCase):
    """The early scenes, polished: the conductor writes the grill answers into story.md's file
    zoom by itself, calls the Risk Scouts, which report back and leave, and thinks its beats."""

    GRILL = FIXTURES / "grill.toml"

    def frames(self, out, scenes=GRILL, scene=1):
        """The stages of one scene of the fixture, from its first frame to its last."""
        render(out, "--preview", scenes=scenes)
        ends = scene_ends(scenes)
        return [workshop(f) for f in film(pathlib.Path(out) / "preview.gif")[ends[scene - 1] + 1:ends[scene] + 1]]

    def test_story_md_fills_with_the_answers_row_by_row_and_shrinks_back(self):
        with tempfile.TemporaryDirectory() as out:
            stages = self.frames(out)
        cover = [Climax.paper(s) for s in stages]
        opened = [k for k, c in enumerate(cover) if c > 0.6]
        self.assertTrue(opened, "an overlay over the tree")
        self.assertLess(cover[-1], 0.1, "gone by the scene's end")
        shown = [stages[k].crop((0, 172, W, WORKSHOP_H)).tobytes() for k in opened]
        rows = [a for k, a in enumerate(shown) if k == 0 or a != shown[k - 1]]
        self.assertGreaterEqual(len(set(rows)), 4, "the journal row, then one row per answer")

    def test_the_scouts_walk_in_when_called_and_off_when_done(self):
        with tempfile.TemporaryDirectory() as out:
            base = self.frames(out, scene=2)
            none = self.frames(out, variant(out, "none.toml", ('called = ["sub:mockup", "sub:spike"]', "called = []"),
                                            scenes=self.GRILL), scene=2)
        self.assertFalse(all(same(a, b) for a, b in zip(base, none)), "they come on")
        self.assertTrue(same(base[-1], none[-1]), "and are gone by the scene's end")

    def test_the_conductor_thinks_its_beats_in_a_polished_scene(self):
        beats = 'beats = ["weighing an answer", "writing story.md"]'
        with tempfile.TemporaryDirectory() as out:
            base = self.frames(out)
            other = self.frames(out, variant(out, "other.toml", (beats, 'beats = ["reading", "writing story.md"]'),
                                             scenes=self.GRILL))
            bare = self.frames(out, variant(out, "bare.toml", (beats, "beats = []"), scenes=self.GRILL))
        self.assertFalse(all(same(a, b) for a, b in zip(base, other)), "each beat drawn as it is")
        self.assertFalse(all(same(a, b) for a, b in zip(base, bare)), "a beat shows on the stage")
        self.assertTrue(same(base[-1], bare[-1]), "and not in the scene's end state")


class Ending(unittest.TestCase):
    """The ending: every sub-agent comes back on stage for the bow, the README comes in and its
    file zoom goes on into its GIF, whose first frame is the film's opening curtain; then the
    curtain falls, carrying the end card."""

    ENDING = FIXTURES / "ending.toml"

    def frames(self, out, scenes=ENDING):
        """The ending scene's stages, from its first frame to its last."""
        render(out, "--preview", scenes=scenes)
        first, last = scene_ends(scenes)[:2]
        return [workshop(f) for f in film(pathlib.Path(out) / "preview.gif")[first + 1:last + 1]]

    @staticmethod
    def velvet(part):
        """The share of a part's pixels in the curtain's deep reds."""
        return sum(n for n, (r, g, b) in part.getcolors(part.width * part.height)
                   if r > 90 and g < 70 and b < 90) / (part.width * part.height)

    def curtain(self, stage):
        """How far down the curtain covers the stage's left edge, above the bots: no text reaches it."""
        return self.velvet(stage.crop((0, 0, 1, 100)))

    def gif(self, stage):
        """How much of the file tree's area shows the curtain: the GIF inside the zoom."""
        return self.velvet(stage.crop((0, 172, W, WORKSHOP_H)))

    def test_the_crew_comes_back_for_the_bow_before_the_curtain_falls(self):
        with tempfile.TemporaryDirectory() as out:
            base = self.frames(out)
            alone = self.frames(out, variant(out, "alone.toml", ('cast = ["sub:scout", "R:std", "I:04"]', "cast = []"),
                                             scenes=self.ENDING))
        fallen = next(k for k, s in enumerate(base) if self.curtain(s) > 0)
        bow = [k for k, (a, b) in enumerate(zip(base, alone)) if not same(a, b)]
        self.assertTrue(bow and bow[0] < fallen, "the crew is on stage before the curtain falls")
        self.assertTrue(same(base[-1], alone[-1]), "and behind it by the end")

    def test_the_readme_zooms_into_its_gif_before_the_curtain_falls(self):
        with tempfile.TemporaryDirectory() as out:
            base = self.frames(out)
            other = self.frames(out, variant(out, "other.toml", ('mirror = "A fixture film"', 'mirror = "Other"'),
                                             scenes=self.ENDING))
            plain = self.frames(out, variant(out, "plain.toml", ('mirror = "A fixture film"\n', ""),
                                             scenes=self.ENDING))
        fallen = next(k for k, s in enumerate(base) if self.curtain(s) > 0)
        opened = [k for k, s in enumerate(base) if Climax.paper(s) > 0.6]
        self.assertTrue(opened and opened[-1] < fallen, "the README's zoom opens before the curtain falls")
        shown = [k for k, s in enumerate(base[:fallen]) if self.gif(s) > 0.2]
        self.assertTrue(shown and opened[0] < shown[0], "then its GIF fills the zoom")
        self.assertFalse(all(same(base[k], other[k]) for k in shown), "showing the film's title")
        down = next(k for k, s in enumerate(plain) if self.curtain(s) > 0)
        self.assertFalse(any(self.gif(s) > 0.2 for s in plain[:down]), "only where the README embeds the film")

    def test_the_curtain_falls_last_carrying_the_end_card(self):
        with tempfile.TemporaryDirectory() as out:
            base = self.frames(out)
            other = self.frames(out, variant(out, "other.toml", ("BSD-2-Clause", "MIT"), scenes=self.ENDING))
        cover = [self.curtain(s) for s in base]
        self.assertEqual(cover[0], 0, "the stage is open as the scene starts")
        self.assertGreater(cover[-1], 0.8, "closed by its end")
        fallen = next(k for k, c in enumerate(cover) if c > 0)
        self.assertEqual(cover[fallen:], sorted(cover[fallen:]), "it falls and stays down")
        self.assertFalse(same(base[-1], other[-1]), "with the end card on it")


def tree_film(directory, folded=2, opened=2, new="new.md"):
    """Two scenes: r/ with a/ holding folded files and b/ holding opened files, then a new file
    carried into b/, which opens b/'s branch and folds a/."""
    files = ["r/", "r/c.md"] + [f"r/a/f{i}.md" for i in range(folded)] + [f"r/b/g{i}.md" for i in range(opened)]
    path = pathlib.Path(directory) / f"tree-{folded}-{opened}-{new}"
    path.write_text(f"""[[scene]]
id = "T0"
video = 2
caption = "The files."
props = {json.dumps(files)}

[[scene]]
id = "T1"
video = 4
caption = "A new file in b."
props = {json.dumps(files + ["r/b/" + new])}
""")
    return path


class FileTree(unittest.TestCase):
    """The files on the set are a tree; only the branch worked on is open, and it fits the stage."""

    def end(self, out, scenes):
        render(out, "--preview", scenes=scenes)
        return workshop(film(pathlib.Path(out) / "preview.gif")[-1])

    def test_a_folded_branch_looks_the_same_however_much_it_holds(self):
        with tempfile.TemporaryDirectory() as out:
            self.assertTrue(same(self.end(out, tree_film(out, folded=2)), self.end(out, tree_film(out, folded=20))))

    def test_an_open_branch_too_long_for_the_stage_folds_to_fit(self):
        with tempfile.TemporaryDirectory() as out:
            short, long_, longer = (self.end(out, tree_film(out, opened=n)) for n in (2, 15, 30))
            renamed = self.end(out, tree_film(out, opened=30, new="zzz.md"))
        self.assertTrue(same(long_, longer), "folded to one line, however many")
        self.assertFalse(same(short, long_), "a branch that fits shows its files")
        self.assertFalse(same(longer, renamed), "the file worked on stays on the stage")


def term_rows(out, text, video=1):
    """The terminal's rows in the last frame of a one-scene film with the given terminal text."""
    path = pathlib.Path(out) / "terminal.toml"
    one_scene(path, cast=(), props=(), terminal=text, video=video)
    render(out, "--preview", "--scene", "A", scenes=path)
    frame = film(pathlib.Path(out) / "preview.gif")[-1]
    return [frame.crop((0, TERM_Y + row * 24, W, TERM_Y + row * 24 + 24)) for row in range(10)]


def blank(part):
    """Whether a terminal holds no text: its background and at most the cursor, top left."""
    part = part.copy()
    part.paste(part.getpixel((W - 1, part.height - 1)), (0, 0, 1 + 12, 24))
    return len(part.getcolors()) == 1


class TerminalDialogue(unittest.TestCase):
    """The terminal reads as a dialogue: each turn under its speaker's label, a skill as a badge,
    one exchange at a time."""

    def test_a_question_and_its_answer_each_take_their_own_colour(self):
        colours = lambda row: set(c for _, c in row.getcolors())
        with tempfile.TemporaryDirectory() as out:
            _, question, _, answer = term_rows(out, "Ready to go?\n> y")[:4]
            _, output, _, command = term_rows(out, "Ready to go.\n> /go")[:4]
        self.assertNotEqual(colours(question), colours(output))
        self.assertNotEqual(colours(answer), colours(command))

    def test_a_stopped_ticket_reads_as_bad_news(self):
        colours = lambda row: set(c for _, c in row.getcolors())
        with tempfile.TemporaryDirectory() as out:
            stopped = term_rows(out, "Stopped: 07")[1]
            none = term_rows(out, "Stopped: none")[1]
            error = term_rows(out, "05: failed")[1]
        self.assertTrue(colours(stopped) <= colours(error), "drawn like an error")
        self.assertFalse(colours(none) <= colours(error), "none stopped is no bad news")

    def test_every_turn_starts_with_its_speakers_label(self):
        with tempfile.TemporaryDirectory() as out:
            asked = term_rows(out, "Should I go?\n> y\nGoing.")
            started = term_rows(out, "Ready.\n> /go\nI see you started /go.")
        claude, you = asked[0], asked[2]
        self.assertFalse(blank(claude) or blank(you), "a label row above each turn")
        self.assertFalse(same(claude, you), "each speaker its own label")
        self.assertTrue(same(started[0], claude) and same(asked[4], claude), "Claude's label, whatever it says")
        self.assertTrue(same(started[2], you), "the human's label, whatever they type")
        self.assertTrue(same(started[4], claude), "Claude answers the skill under its label")

    def test_a_skill_shows_as_a_badge_an_answer_as_text(self):
        def filled(row):
            box = ImageChops.difference(row, Image.new("RGB", row.size, row.getpixel((W - 1, 0)))).getbbox()
            inside = row.crop(box)
            return sum(n for n, c in inside.getcolors() if c != row.getpixel((W - 1, 0))) / (inside.width * inside.height)
        with tempfile.TemporaryDirectory() as out:
            skill = term_rows(out, "Ready.\n> /go\nI see you started /go.")[3]
            answer = term_rows(out, "Ready?\n> go\nGoing.")[3]
        self.assertGreater(filled(skill), 0.5, "a filled badge")
        self.assertLess(filled(answer), 0.5, "plain text")

    def test_the_terminal_is_empty_after_each_answer(self):
        with tempfile.TemporaryDirectory() as out:
            path = pathlib.Path(out) / "dialogue.toml"
            one_scene(path, cast=(), props=(), video=12, terminal="Should I go?\n> y\n\nShould I stay?\n> n")
            render(out, "--preview", "--scene", "A", scenes=path)
            frames = [terminal(f) for f in film(pathlib.Path(out) / "preview.gif")]
        states = [blank(f) for f in frames]
        runs = [k for k, s in enumerate(states) if k == 0 or s != states[k - 1]]
        self.assertEqual([states[k] for k in runs], [True, False, True, False], "empty, Q and A, empty, Q and A")
        first, second = frames[runs[2] - 1], frames[-1]
        self.assertFalse(same(first, second), "the second exchange stands alone")

    def test_a_skill_badge_the_conductor_carries_shows_the_whole_skill_name(self):
        def stages(out, skill):
            path = pathlib.Path(out) / f"{skill[1:]}.toml"
            one_scene(path, cast=(), props=(), video=8, terminal=f"> {skill}\nI see you started {skill}.")
            render(out, "--preview", "--scene", "A", scenes=path)
            return [workshop(f) for f in film(pathlib.Path(out) / "preview.gif")]
        with tempfile.TemporaryDirectory() as out:
            whole, other = stages(out, "/setup-project"), stages(out, "/setup-projext")
        self.assertTrue(any(not same(a, b) for a, b in zip(whole, other)), "its last letters are carried too")

    def test_the_humans_lines_and_claudes_are_drawn_in_two_faces(self):
        def mask(row):  # "go home now", columns 2 to 12, as ink or background, lit or greyed out
            part = row.crop((1 + 2 * 12, 0, 1 + 13 * 12, 24))
            ground = row.getpixel((W - 1, 0))
            return bytes(c != ground for c in part.getdata())
        with tempfile.TemporaryDirectory() as out:
            claude = term_rows(out, "- go home now")[1]
            human = term_rows(out, "$ go home now")[1]
        self.assertTrue(mask(claude) != mask(human), "the same text, another face")


class Reproducible(unittest.TestCase):
    def test_a_re_render_gives_identical_frames(self):
        with tempfile.TemporaryDirectory() as one, tempfile.TemporaryDirectory() as two:
            render(one)
            render(two)
            one, two = pathlib.Path(one), pathlib.Path(two)
            self.assertEqual(mp4_frames(one / "movie.mp4")[1], mp4_frames(two / "movie.mp4")[1])


def one_scene(path, scene_id="A", uses=(), beats=(), caption="A plain caption.", cast=("sub:x",),
              props=("story.md",), terminal="$ claude", title=None, credits=(), presenter=None, chapter=None,
              video=1, called=(), zoom=None, zoom_rows=(), badge=None, end_card=()):
    """Write a scene file: one scene with the given text, then a plain one."""
    curtain = f'curtain = "closed"\ntitle = "{title}"\ncredits = {json.dumps(list(credits))}\n' if title else ""
    curtain += f'curtain = "closed"\nend_card = {json.dumps(list(end_card))}\n' if end_card else ""
    curtain += f'presenter = "{presenter}"\n' if presenter else ""
    curtain += f'chapter = "{chapter}"\n' if chapter else ""
    curtain += f'called = {json.dumps(list(called))}\n' if called else ""
    curtain += f'zoom = "{zoom}"\nzoom_rows = {json.dumps(list(zoom_rows))}\n' if zoom else ""
    curtain += f'badge = "{badge}"\n' if badge else ""
    path.write_text(f"""[[scene]]
id = "{scene_id}"
video = {video}
{curtain}values = {json.dumps(list(uses))}
caption = '''{caption}'''
cast = {json.dumps(list(cast))}
props = {json.dumps(list(props))}
terminal = '''
{terminal}
'''
beats = {json.dumps(list(beats))}

[[scene]]
id = "Z"
video = 1
caption = "A plain scene."
""")


END_CARD = dict(props=["{end_card.repo_url}", "questions: {end_card.contact}", "numbers as of 2026-12-04"],
                uses=["end_card.repo_url", "end_card.contact"])


class ScrubCheck(unittest.TestCase):
    """The username and owner come from fixtures/identity.toml, never from this machine's git."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = pathlib.Path(self.tmp.name)
        self.out = self.dir / "out"

    def tearDown(self):
        self.tmp.cleanup()

    def render_scene(self, *args, values=FIXTURES / "values.toml", identity=FIXTURES / "identity.toml",
                     **scene):
        self.out = self.dir / f"out{len(list(self.dir.glob('out*')))}"  # fresh per render
        one_scene(self.dir / "scenes.toml", **scene)
        return run_render(self.out, *args, scenes=self.dir / "scenes.toml", values=values,
                          identity=identity)

    def identity(self, **entries):
        path = self.dir / "identity.toml"
        path.write_text("".join(f'{k} = "{v}"\n' for k, v in entries.items()))
        return path

    def assertRefused(self, done, scene_id, field, kind):
        self.assertNotEqual(done.returncode, 0, done.stderr)
        self.assertIn(f"scene {scene_id} {field}: {kind}", done.stderr)
        self.assertFalse(self.out.exists() and any(self.out.iterdir()), "a failed render wrote output")
        for private in ("Fixture Person", "fx-owner"):  # rule 5: never echoed
            self.assertNotIn(private.lower(), (done.stdout + done.stderr).lower())

    def assertRendered(self, done):
        self.assertEqual(done.returncode, 0, done.stderr)

    def test_each_forbidden_class_fails_and_names_the_field(self):
        cases = [
            ("username", "caption", "Thanks, fixture person!"),
            ("username", "terminal", "> Fixture\n  Person"),
            ("GitHub owner", "props", ["made by FX-Owner"]),
            ("username", "cast", ["R:Fixture Person"]),
            ("email", "terminal", "$ mail bob@example.org"),
            ("account ID or ARN", "caption", "account 123456789012"),
            ("account ID or ARN", "terminal", "arn:aws:s3:::bucket"),
            ("hostname or URL", "props", ["build.example.com"]),
            ("hostname or URL", "terminal", "$ curl http://10.0.0.7/x"),
            ("absolute path", "terminal", "$ cat /home/someone/notes"),
            ("absolute path", "props", ["~/notes"]),
            ("commit hash", "terminal", "fixed in 5ef1a74"),
            ("finding text", "caption", "C3: the caption overflows."),
            ("finding text", "terminal", "Co-Authored-By: a bot"),
            ("timestamp", "terminal", "round 1 2026-12-04T15:30Z"),
            ("timestamp", "caption", "Reviewed at 15:30."),
            ("timestamp", "props", ["as of 2026-12-04"]),
            ("email", "terminal", "> mail bob@example.org"),  # also what the conductor carries
            ("hostname or URL", "title", "Filmed at www.example.com"),  # on the curtain
        ]
        for kind, field, text in cases:
            with self.subTest(kind=kind, text=text):
                self.assertRefused(self.render_scene(**{field: text}), "A", field, kind)

    def test_a_forbidden_value_in_a_prop_or_a_beat_fails(self):
        values = self.dir / "values.toml"
        values.write_text('[repo]\nsource = "logs"\nas_of = 2026-12-04\nname = "bob@example.org"\n')
        self.assertRefused(self.render_scene(values=values, props=["{repo.name}"], uses=["repo.name"]),
                           "A", "props", "email")
        self.assertRefused(self.render_scene(beats=["reading example.com"]), "A", "beats", "hostname or URL")

    def test_the_allowed_set_passes(self):
        self.assertRendered(self.render_scene(
            caption="Opus writes, Sonnet reviews #2: 7 findings.",
            cast=["R:Sonnet", "I:04", "M:merge", "sub:mockup"],
            props=["/deliver", "AGENTS.md", "docs/agents/", "scripts/check", ".stories/2-dev-process-movie/",
                   "issues/done/", "issues/04..15", "base..HEAD"],
            terminal="$ claude\n> /implement-story 2\n 05 Scrub check\n     Blocked by: 04\n"
                     "round 1: 7 findings\nGrill 4/6: cap the GIF at 60 s?",
            beats=["reading spec.md", "red, green: tdd"]))

    def test_the_repo_url_and_contact_pass_on_the_end_card_only(self):
        self.assertRendered(self.render_scene(scene_id="S12", **END_CARD))
        self.assertRendered(self.render_scene("--preview", scene_id="S12", **END_CARD))
        elsewhere = self.render_scene(scene_id="S11", **END_CARD)
        self.assertRefused(elsewhere, "S11", "props", "hostname or URL")
        self.assertRefused(elsewhere, "S11", "props", "email")

    def test_the_end_card_is_scrubbed_and_lets_the_url_contact_and_date_through_on_s12_only(self):
        card = dict(end_card=["numbers as of 2026-12-04", "{end_card.repo_url}", "questions: {end_card.contact}"],
                    uses=["end_card.repo_url", "end_card.contact"], props=())
        self.assertRendered(self.render_scene(scene_id="S12", **card))
        elsewhere = self.render_scene(scene_id="S11", **card)
        for kind in ("hostname or URL", "email", "timestamp"):
            self.assertRefused(elsewhere, "S11", "end_card", kind)

    def test_other_urls_and_emails_fail_on_the_end_card(self):
        for kind, text in (("hostname or URL", "https://github.com/other/repo"),
                           ("email", "bob@botrefugium.com")):
            with self.subTest(text=text):
                self.assertRefused(self.render_scene(scene_id="S12", props=[text]), "S12", "props", kind)

    def test_the_repo_url_fails_when_it_is_not_the_origin_remote(self):
        identity = self.identity(username="Fixture Person", origin="https://github.com/someone/fx-repo")
        self.assertRefused(self.render_scene(scene_id="S12", identity=identity, **END_CARD),
                           "S12", "props", "hostname or URL")

    def test_the_presenter_name_passes_on_the_presenter_card_only(self):
        values = self.dir / "values.toml"
        values.write_text('[opening]\nsource = "logs"\nas_of = 2026-12-04\npresenter = "Fixture Person"\n')
        name = dict(values=values, uses=["opening.presenter"], title="A title")
        self.assertRendered(self.render_scene(presenter="{opening.presenter}", **name))
        self.assertRendered(self.render_scene("--preview", presenter="{opening.presenter}", **name))
        for field, text in (("caption", "By {opening.presenter}."), ("title", "{opening.presenter} presents"),
                            ("terminal", "Hi {opening.presenter}."), ("chapter", "Chapter 1 by {opening.presenter}")):
            with self.subTest(field=field):
                self.assertRefused(self.render_scene(presenter="{opening.presenter}", **name | {field: text}),
                                   "A", field, "username")
        self.assertRefused(self.render_scene(presenter="Fixture Person", title="A title"), "A", "presenter", "username")
        self.assertRefused(self.render_scene(presenter="{opening.presenter} of www.example.com", **name),
                           "A", "presenter", "hostname or URL")

    def test_finding_rows_in_a_file_zoom_pass_the_finding_text_class_only(self):
        zoom = dict(called=["R:std"], zoom="story.md", zoom_rows=["round 1", "C1 std: a name is unclear open"])
        self.assertRendered(self.render_scene(**zoom))
        for kind, row in (("email", "C1 std: mail bob@example.org"), ("username", "C1 by Fixture Person"),
                          ("timestamp", "C1 std: at 15:30")):
            with self.subTest(kind=kind):
                self.assertRefused(self.render_scene(**zoom | dict(zoom_rows=["round 1", row])), "A", "zoom", kind)
        self.assertRefused(self.render_scene(**zoom | dict(caption="C1 std: a name is unclear")),
                           "A", "caption", "finding text")

    def test_the_badge_and_called_reviewers_are_scrubbed(self):
        self.assertRefused(self.render_scene(badge="Fixture Person reviews", called=["R:std"]), "A", "badge", "username")
        self.assertRefused(self.render_scene(called=["R:fixture person"]), "A", "called", "username")

    def test_tree_lines_and_name_cards_are_scrubbed(self):
        self.assertRefused(self.render_scene(props=["notes/build.example.com"]), "A", "tree", "hostname or URL")
        self.assertRefused(self.render_scene(cast=["sub:fixture person"]), "A", "cards", "username")
        self.assertRefused(self.render_scene(title="Starring", credits=["main", "sub:fixture person"]),
                           "A", "cards", "username")

    def test_an_unreadable_username_or_owner_fails_and_the_other_classes_still_run(self):
        for entries, says in (({"origin": "https://github.com/fx-owner/fx-repo"}, "cannot read the username"),
                              ({"username": "Fixture Person"}, "cannot read the GitHub owner")):
            with self.subTest(says=says):
                done = self.render_scene(identity=self.identity(**entries), caption="mail bob@example.org")
                self.assertRefused(done, "A", "caption", "email")
                self.assertIn(says, done.stderr)


def stage(frame):
    return workshop(frame)


def terminal(frame):
    return frame.crop((0, TERM_Y, W, H))


def greyed(part):
    """Whether a part of a frame is drawn in greys only (a lit stage or terminal never is)."""
    return ImageChops.difference(part, part.convert("L").convert("RGB")).getbbox() is None


class RealSceneFile(NoCut, unittest.TestCase):
    """The real scene file, rendered once in preview."""

    @classmethod
    def setUpClass(cls):
        cls.scenes = tomllib.loads((MOVIE / "scenes.toml").read_text())["scene"]
        values = tomllib.loads((MOVIE / "values.toml").read_text())
        with tempfile.TemporaryDirectory() as out:
            identity = pathlib.Path(out) / "identity.toml"  # stands in for git: the repo's own origin
            identity.write_text(f'username = "Fixture Person"\norigin = "{values["end_card"]["repo_url"]}"\n')
            render(out, "--preview", scenes=MOVIE / "scenes.toml", values=MOVIE / "values.toml", identity=identity)
            with Image.open(pathlib.Path(out) / "preview.gif") as im:
                cls.size, cls.total_ms = im.size, 0
                for i in range(im.n_frames):
                    im.seek(i)
                    cls.total_ms += im.info["duration"]
            cls.frames = film(pathlib.Path(out) / "preview.gif")
        # each frame's stage and terminal: (pixels, greyed out), computed once per stored frame
        seen = {}
        cls.halves = [seen.get(id(f)) or seen.setdefault(id(f), tuple((part(f).tobytes(), greyed(part(f)))
                                                                       for part in (stage, terminal)))
                      for f in cls.frames]

    def test_the_real_film_renders_in_preview_as_one_take(self):
        self.assertEqual([s["id"] for s in self.scenes], ["S0", "S0a"] + [f"S{n}" for n in range(1, 13)])
        self.assertEqual(self.size, (540, 675))
        self.assertEqual(self.total_ms // 100, round(sum(s["video"] for s in self.scenes) * 10))
        self.assertNoCut(self.frames, scene_ends(MOVIE / "scenes.toml"))

    def test_every_sub_agent_comes_back_for_the_bow(self):
        called = {c for s in self.scenes for c in s.get("called", [])}
        self.assertTrue(called, "the film calls sub-agents")
        self.assertLessEqual(called, set(self.scenes[-1]["cast"]))

    def test_deliver_plays_no_role_in_the_film(self):
        self.assertNotIn("/deliver", json.dumps(self.scenes))

    def test_the_film_runs_about_8_minutes_or_longer(self):
        total = sum(s["video"] for s in self.scenes)
        self.assertTrue(7 * 60 <= total <= 10 * 60, total)

    def test_the_stage_and_the_terminal_never_change_at_once(self):
        both = [k for k in range(1, len(self.halves))
                if all(a[0] != b[0] for a, b in zip(self.halves[k - 1], self.halves[k]))]
        self.assertEqual(both, [])

    def test_the_inactive_half_is_greyed_out_at_about_a_third_of_its_brightness(self):
        for k in range(1, len(self.halves)):
            for (before, _), (now, grey), (_, other_grey) in zip(self.halves[k - 1], self.halves[k],
                                                                 reversed(self.halves[k])):
                if before != now and not grey:  # one half at work: the other is greyed out
                    self.assertTrue(other_grey, k)
        dimmed = 0
        for k in range(1, len(self.halves)):
            for h, part in enumerate((stage, terminal)):
                if not self.halves[k - 1][h][1] and self.halves[k][h][1]:
                    dimmed += 1
                    ratio = brightness_of(part(self.frames[k])) / brightness_of(part(self.frames[k - 1]))
                    self.assertTrue(0.2 < ratio < 0.45, (k, ratio))
        self.assertGreater(dimmed, len(self.scenes))

    def test_after_a_switch_the_newly_active_half_holds_still_for_half_a_second(self):
        switches = 0
        for k in range(1, len(self.halves) - 5):
            for h in (0, 1):
                if self.halves[k - 1][h][1] and not self.halves[k][h][1]:
                    switches += 1
                    held = {self.halves[i][h][0] for i in range(k, k + 5)}  # 0.5 s at 10 fps
                    self.assertEqual(len(held), 1, k)
        self.assertGreater(switches, 2 * len(self.scenes))


if __name__ == "__main__":
    unittest.main()
