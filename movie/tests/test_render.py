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
W, H, WORKSHOP_H, TERM_Y = 540, 675, 350, 415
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

    def test_the_full_render_makes_the_mp4_only(self):
        self.assertEqual([p.name for p in self.out.iterdir()], ["movie.mp4"])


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
        stage = (0, 0, W, WORKSHOP_H - 12)  # the workshop above the beat line
        self.assertTrue(same(frames[0].crop(stage), frames[scene_ends(FIXTURES / "scenes.toml")[0]].crop(stage)))

    def test_the_terminal_is_one_session_that_is_never_cleared(self):
        with tempfile.TemporaryDirectory() as out:
            render(out, "--preview")
            frames = film(pathlib.Path(out) / "preview.gif")
        first_line = (0, TERM_Y, W, TERM_Y + 24)  # scene A's "$ claude"
        a_end = frames[scene_ends(FIXTURES / "scenes.toml")[0]].crop(first_line)
        self.assertGreater(len(a_end.getcolors()), 1, "scene A's first terminal line is drawn")
        self.assertTrue(same(frames[-1].crop(first_line), a_end))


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
    return frame.crop((0, 0, W, WORKSHOP_H))


def brightness(frame):
    return ImageStat.Stat(workshop(frame).convert("L")).mean[0]


class Opening(NoCut, unittest.TestCase):
    """The film opens on a closed curtain over a dark stage; the curtain lifts, the files wake
    the bots, and the polished opening hands over to the animatic."""

    def frames(self, out, scenes, *args):
        render(out, "--preview", *args, scenes=scenes)
        return film(pathlib.Path(out) / "preview.gif")

    def test_the_opening_hands_over_to_the_animatic_without_a_cut(self):
        opening = FIXTURES / "opening.toml"
        with tempfile.TemporaryDirectory() as out:
            self.assertNoCut(self.frames(out, opening), scene_ends(opening))

    def test_a_closed_curtain_hides_the_stage_and_carries_the_title(self):
        with tempfile.TemporaryDirectory() as out:
            closed = self.frames(out, FIXTURES / "opening.toml", "--scene", "O0")
            behind = self.frames(out, variant(out, "behind.toml", ('cast = ["R:std", "I:impl"]\nprops = []',
                                                                   'cast = ["M:merge"]\nprops = ["frame"]')),
                                 "--scene", "O0")
            titled = self.frames(out, variant(out, "titled.toml", ("A fixture film", "Another title")),
                                 "--scene", "O0")
        self.assertTrue(same(workshop(closed[-1]), workshop(behind[-1])), "the curtain hides the stage")
        self.assertFalse(same(workshop(closed[-1]), workshop(titled[-1])), "the curtain shows the title")

    def test_the_stage_is_dark_until_the_lights_come_on(self):
        with tempfile.TemporaryDirectory() as out:
            dark = self.frames(out, variant(out, "dark.toml", ('curtain = "closed"\n', "")), "--scene", "O0")
            lit = self.frames(out, variant(out, "lit.toml", ('curtain = "closed"\n', ""), ('lights = "off"\n', "")),
                              "--scene", "O0")
            opening = self.frames(out, FIXTURES / "opening.toml")
        self.assertLess(brightness(dark[-1]), 0.6 * brightness(lit[-1]))
        lifted = opening[scene_ends(FIXTURES / "opening.toml")[1]]  # the stage at the end of O1
        self.assertGreater(brightness(lifted), 0.9 * brightness(lit[-1]))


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


class TerminalColours(unittest.TestCase):
    def colours(self, out, terminal):
        path = pathlib.Path(out) / "terminal.toml"
        one_scene(path, cast=(), props=(), terminal=terminal)
        render(out, "--preview", "--scene", "A", scenes=path)
        frame = film(pathlib.Path(out) / "preview.gif")[-1]
        return [set(c for _, c in frame.crop((0, TERM_Y + row * 24, W, TERM_Y + row * 24 + 24)).getcolors())
                for row in range(2)]

    def test_a_question_and_its_answer_each_take_their_own_colour(self):
        with tempfile.TemporaryDirectory() as out:
            question, answer = self.colours(out, "Ready to go?\n> y")
            output, command = self.colours(out, "Ready to go.\n> /go")
        self.assertNotEqual(question, output)
        self.assertNotEqual(answer, command)


class Reproducible(unittest.TestCase):
    def test_a_re_render_gives_identical_frames(self):
        with tempfile.TemporaryDirectory() as one, tempfile.TemporaryDirectory() as two:
            render(one)
            render(two)
            one, two = pathlib.Path(one), pathlib.Path(two)
            self.assertEqual(mp4_frames(one / "movie.mp4")[1], mp4_frames(two / "movie.mp4")[1])


def one_scene(path, scene_id="A", uses=(), beats=(), caption="A plain caption.", cast=("sub:x",),
              props=("story.md",), terminal="$ claude", title=None):
    """Write a scene file: one scene with the given text, then a plain one."""
    curtain = f'curtain = "closed"\ntitle = "{title}"\n' if title else ""
    path.write_text(f"""[[scene]]
id = "{scene_id}"
video = 1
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

    def test_other_urls_and_emails_fail_on_the_end_card(self):
        for kind, text in (("hostname or URL", "https://github.com/other/repo"),
                           ("email", "bob@botrefugium.com")):
            with self.subTest(text=text):
                self.assertRefused(self.render_scene(scene_id="S12", props=[text]), "S12", "props", kind)

    def test_the_repo_url_fails_when_it_is_not_the_origin_remote(self):
        identity = self.identity(username="Fixture Person", origin="https://github.com/someone/fx-repo")
        self.assertRefused(self.render_scene(scene_id="S12", identity=identity, **END_CARD),
                           "S12", "props", "hostname or URL")

    def test_tree_lines_and_name_cards_are_scrubbed(self):
        self.assertRefused(self.render_scene(props=["notes/build.example.com"]), "A", "tree", "hostname or URL")
        self.assertRefused(self.render_scene(cast=["sub:fixture person"]), "A", "cards", "username")

    def test_an_unreadable_username_or_owner_fails_and_the_other_classes_still_run(self):
        for entries, says in (({"origin": "https://github.com/fx-owner/fx-repo"}, "cannot read the username"),
                              ({"username": "Fixture Person"}, "cannot read the GitHub owner")):
            with self.subTest(says=says):
                done = self.render_scene(identity=self.identity(**entries), caption="mail bob@example.org")
                self.assertRefused(done, "A", "caption", "email")
                self.assertIn(says, done.stderr)


class RealSceneFile(NoCut, unittest.TestCase):
    def test_the_real_film_renders_in_preview_as_one_take(self):
        scenes = tomllib.loads((MOVIE / "scenes.toml").read_text())["scene"]
        with tempfile.TemporaryDirectory() as out:
            render(out, "--preview", scenes=MOVIE / "scenes.toml", values=MOVIE / "values.toml")
            size, total_ms, _ = gif_frames(pathlib.Path(out) / "preview.gif")
            frames = film(pathlib.Path(out) / "preview.gif")
        self.assertEqual([s["id"] for s in scenes], ["S0", "S0a"] + [f"S{n}" for n in range(1, 13)])
        self.assertEqual(size, (540, 675))
        self.assertEqual(total_ms // 100, round(sum(s["video"] for s in scenes) * 10))
        self.assertNoCut(frames, scene_ends(MOVIE / "scenes.toml"))

    def test_the_film_runs_about_7_to_8_minutes(self):
        total = sum(s["video"] for s in tomllib.loads((MOVIE / "scenes.toml").read_text())["scene"])
        self.assertTrue(7 * 60 <= total <= 8 * 60, total)


if __name__ == "__main__":
    unittest.main()
