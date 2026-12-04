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


def render(out, *args, scenes=FIXTURES / "scenes.toml", values=FIXTURES / "values.toml"):
    env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"}
    cmd = ["uv", "run", "--quiet", "--locked", "--no-python-downloads", str(MOVIE / "render.py"),
           "--scenes", str(scenes), "--values", str(values), "--out", str(out), *args]
    done = subprocess.run(cmd, capture_output=True, text=True, env=env)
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
