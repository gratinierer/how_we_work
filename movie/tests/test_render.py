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
from PIL import Image, ImageChops

HERE = pathlib.Path(__file__).resolve().parent
MOVIE = HERE.parent
FIXTURES = HERE / "fixtures"

# Fixture durations in seconds (fixtures/scenes.toml): video A 1, B 2, C 1; GIF A 1, B dropped, C 2.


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
        self.assertEqual(size, (216, 270))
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

    def test_gif_is_648x810_at_10_fps_over_the_gif_durations_without_dropped_scenes(self):
        size, total_ms, _ = gif_frames(self.out / "movie.gif")
        self.assertEqual(size, (648, 810))
        self.assertEqual(total_ms // 100, (1 + 2) * 10)


class SceneFilter(unittest.TestCase):
    def test_renders_only_the_named_scenes(self):
        with tempfile.TemporaryDirectory() as out:
            render(out, "--preview", "--scene", "B")
            _, only_b, _ = gif_frames(pathlib.Path(out) / "preview.gif")
            render(out, "--preview", "--scene", "A", "--scene", "C")
            _, a_and_c, _ = gif_frames(pathlib.Path(out) / "preview.gif")
        self.assertEqual(only_b // 100, 2 * 10)
        self.assertEqual(a_and_c // 100, (1 + 1) * 10)

    def test_a_full_render_of_only_gif_dropped_scenes_writes_the_video_and_no_gif(self):
        with tempfile.TemporaryDirectory() as out:
            render(out, "--scene", "B")
            meta, video = mp4_frames(pathlib.Path(out) / "movie.mp4")
            self.assertEqual(len(video), 2 * 30)
            self.assertFalse((pathlib.Path(out) / "movie.gif").exists())

    def test_an_unknown_scene_fails(self):
        with tempfile.TemporaryDirectory() as out, self.assertRaises(AssertionError):
            render(out, "--preview", "--scene", "Z")


class ContactSheet(unittest.TestCase):
    def last_preview_frame(self, out, scene_id, scenes):
        render(out, "--preview", "--scene", scene_id, scenes=scenes)
        return gif_frames(pathlib.Path(out) / "preview.gif")[2][-1]

    def test_one_tile_per_scene_in_scene_file_order(self):
        with tempfile.TemporaryDirectory() as out:
            reordered = pathlib.Path(out) / "scenes.toml"
            blocks = (FIXTURES / "scenes.toml").read_text().split("[[scene]]")
            reordered.write_text("[[scene]]".join([blocks[0], blocks[3], blocks[1], blocks[2]]))
            render(out, "--contact-sheet", scenes=reordered)
            sheet = Image.open(pathlib.Path(out) / "contact-sheet.png").convert("RGB")
            self.assertEqual(sheet.size, (3 * 216, 270))
            for k, scene_id in enumerate(["C", "A", "B"]):
                tile = sheet.crop((k * 216, 0, (k + 1) * 216, 270))
                self.assertTrue(same(tile, self.last_preview_frame(out, scene_id, reordered)), scene_id)


class Reproducible(unittest.TestCase):
    def test_a_re_render_gives_identical_frames(self):
        with tempfile.TemporaryDirectory() as one, tempfile.TemporaryDirectory() as two:
            render(one)
            render(two)
            one, two = pathlib.Path(one), pathlib.Path(two)
            self.assertEqual((one / "movie.gif").read_bytes(), (two / "movie.gif").read_bytes())
            self.assertEqual(mp4_frames(one / "movie.mp4")[1], mp4_frames(two / "movie.mp4")[1])


def one_scene(path, scene_id="A", gif=1, uses=(), beats=(), caption="A plain caption.",
              workshop="   [o_o]", terminal="$ claude"):
    """Write a scene file: one scene with the given text, then a plain one (so the GIF is never empty)."""
    path.write_text(f"""[[scene]]
id = "{scene_id}"
video = 1
gif = {json.dumps(gif)}
frame = "animatic"
values = {json.dumps(list(uses))}
caption = '''{caption}'''
workshop = '''
{workshop}
'''
terminal = '''
{terminal}
'''
beats = {json.dumps(list(beats))}

[[scene]]
id = "Z"
video = 1
gif = 1
frame = "animatic"
caption = "A plain scene."
""")


END_CARD = dict(workshop="{end_card.repo_url}\nquestions: {end_card.contact}\nnumbers as of 2026-12-04",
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
            ("GitHub owner", "workshop", "   made by FX-Owner"),
            ("email", "terminal", "$ mail bob@example.org"),
            ("account ID or ARN", "caption", "account 123456789012"),
            ("account ID or ARN", "terminal", "arn:aws:s3:::bucket"),
            ("hostname or URL", "workshop", "   see build.example.com"),
            ("hostname or URL", "terminal", "$ curl http://10.0.0.7/x"),
            ("absolute path", "terminal", "$ cat /home/someone/notes"),
            ("absolute path", "workshop", "   ## ~/notes"),
            ("commit hash", "terminal", "fixed in 5ef1a74"),
            ("finding text", "caption", "C3: the caption overflows."),
            ("finding text", "terminal", "Co-Authored-By: a bot"),
            ("timestamp", "terminal", "round 1 2026-12-04T15:30Z"),
            ("timestamp", "caption", "Reviewed at 15:30."),
            ("timestamp", "workshop", "   numbers as of 2026-12-04"),
        ]
        for kind, field, text in cases:
            with self.subTest(kind=kind, text=text):
                self.assertRefused(self.render_scene(**{field: text}), "A", field, kind)

    def test_a_forbidden_value_in_a_frame_or_a_beat_fails(self):
        values = self.dir / "values.toml"
        values.write_text('[repo]\nsource = "logs"\nas_of = 2026-12-04\nname = "bob@example.org"\n')
        self.assertRefused(self.render_scene(values=values, workshop="   [o_o] {repo.name}", uses=["repo.name"]),
                           "A", "workshop", "email")
        self.assertRefused(self.render_scene(beats=["reading example.com"]), "A", "beats", "hostname or URL")

    def test_the_allowed_set_passes(self):
        self.assertRendered(self.render_scene(
            caption="Opus writes, Sonnet reviews #2: 7 findings.",
            workshop="   /start-story > /review-code > /deliver\n   ## AGENTS.md docs/agents/ scripts/check\n"
                     "   .stories/2-dev-process-movie/\n   issues/done/\n   [04]--->[15]  base..HEAD",
            terminal="$ claude\n> /implement-story 2\n 05 Scrub check\n     Blocked by: 04\n"
                     "round 1: 7 findings\nGrill 4/6: cap the GIF at 60 s?",
            beats=["reading spec.md", "red, green: tdd"]))

    def test_the_repo_url_and_contact_pass_on_the_video_end_card_only(self):
        self.assertRendered(self.render_scene(scene_id="S12", gif="dropped", **END_CARD))
        self.assertRendered(self.render_scene("--preview", scene_id="S12", gif=1, **END_CARD))
        # Elsewhere, and in the GIF cut of the end card, they are forbidden.
        elsewhere = self.render_scene(scene_id="S11", gif="dropped", **END_CARD)
        self.assertRefused(elsewhere, "S11", "workshop", "hostname or URL")
        self.assertRefused(elsewhere, "S11", "workshop", "email")
        self.assertRefused(self.render_scene(scene_id="S12", gif=1, **END_CARD), "S12", "workshop", "email")

    def test_other_urls_and_emails_fail_on_the_end_card(self):
        for kind, text in (("hostname or URL", "https://github.com/other/repo"),
                           ("email", "bob@botrefugium.com")):
            with self.subTest(text=text):
                self.assertRefused(self.render_scene(scene_id="S12", gif="dropped", workshop=text),
                                   "S12", "workshop", kind)

    def test_the_repo_url_fails_when_it_is_not_the_origin_remote(self):
        identity = self.identity(username="Fixture Person", origin="https://github.com/someone/fx-repo")
        self.assertRefused(self.render_scene(scene_id="S12", gif="dropped", identity=identity, **END_CARD),
                           "S12", "workshop", "hostname or URL")

    def test_an_unreadable_username_or_owner_fails_and_the_other_classes_still_run(self):
        for entries, says in (({"origin": "https://github.com/fx-owner/fx-repo"}, "cannot read the username"),
                              ({"username": "Fixture Person"}, "cannot read the GitHub owner")):
            with self.subTest(says=says):
                done = self.render_scene(identity=self.identity(**entries), caption="mail bob@example.org")
                self.assertRefused(done, "A", "caption", "email")
                self.assertIn(says, done.stderr)


class RealSceneFile(unittest.TestCase):
    def test_the_real_film_renders_in_preview(self):
        scenes = tomllib.loads((MOVIE / "scenes.toml").read_text())["scene"]
        with tempfile.TemporaryDirectory() as out:
            render(out, "--preview", scenes=MOVIE / "scenes.toml", values=MOVIE / "values.toml")
            size, total_ms, _ = gif_frames(pathlib.Path(out) / "preview.gif")
        self.assertEqual([s["id"] for s in scenes], ["S0", "S0a"] + [f"S{n}" for n in range(1, 13)])
        self.assertEqual(size, (216, 270))
        self.assertEqual(total_ms // 100, round(sum(s["video"] for s in scenes) * 10))


if __name__ == "__main__":
    unittest.main()
