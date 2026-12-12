#!/usr/bin/env python3
"""Self-check for make_seamless_loop.py.

Builds short synthetic clips with ffmpeg's lavfi sources (testsrc / color)
and checks frame count, duration, and that the audio track is gone.

Run:
  python scripts/test_make_seamless_loop.py
  python scripts/make_seamless_loop.py --self-check
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_seamless_loop as loop  # noqa: E402


def _ffmpeg(*args: str) -> None:
    proc = subprocess.run(
        ["ffmpeg", "-y", "-nostdin", "-hide_banner", "-loglevel", "error", *args],
        text=True,
        capture_output=True,
        stdin=subprocess.DEVNULL,
    )
    if proc.returncode != 0:
        raise AssertionError(proc.stderr or proc.stdout)


class SeamlessLoopTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        if shutil.which("ffmpeg") is None or shutil.which("ffprobe") is None:
            raise unittest.SkipTest("ffmpeg and ffprobe must be on PATH")

    def test_choose_cut_index_picks_latest_tie_in_the_window(self) -> None:
        # Frames before the halfway mark are ignored. The two equal lows in
        # the second half resolve to the later index.
        scores = [0.0, 9.0, 9.0, 1.0, 4.0, 1.0]
        self.assertEqual(loop.choose_cut_index(scores, 0.5), 5)

    def test_trimlast_drops_last_frame_and_strips_audio(self) -> None:
        with tempfile.TemporaryDirectory(prefix="seamless loop ") as tmp:
            src = os.path.join(tmp, "clip.mp4")
            dst = os.path.join(tmp, "out.mp4")
            # Frame 0 and frame 11 share the same box. trimlast must drop
            # frame 11 so the loop does not show that picture twice.
            _ffmpeg(
                "-f", "lavfi", "-i", "color=c=black:s=160x90:r=10",
                "-f", "lavfi", "-i", "sine=frequency=440:sample_rate=44100",
                "-vf",
                "format=yuv444p,geq="
                "lum='if(eq(N,0)+eq(N,11),"
                "if(between(X,8,35)*between(Y,20,60),235,16),"
                "if(between(X,90,120)*between(Y,20,60),235,16))':"
                "cb=128:cr=128,format=yuv420p",
                "-frames:v", "12",
                "-shortest",
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "ultrafast", "-crf", "8",
                "-c:a", "aac",
                src,
            )
            src_info = loop.probe_video(src, count_frames=True)
            self.assertEqual(src_info.nb_frames, 12)
            self.assertGreaterEqual(src_info.audio_streams, 1)
            self.assertLess(loop.endpoint_difference(src, 11), 1.0)

            loop.make_trimlast_loop(src, dst, crf=18, preset="ultrafast")
            out = loop.probe_video(dst, count_frames=True)
            self.assertEqual(out.nb_frames, 11)
            self.assertEqual(out.audio_streams, 0)
            self.assertEqual((out.width, out.height), (160, 90))
            self.assertAlmostEqual(out.duration, 11 / 10, delta=0.15)
            # The duplicate end is gone, so the new last frame differs from frame 0.
            self.assertGreater(loop.endpoint_difference(dst, out.nb_frames - 1), 10.0)

    def test_bestcut_trims_at_the_frame_that_matches_frame_zero(self) -> None:
        with tempfile.TemporaryDirectory(prefix="seamless loop ") as tmp:
            src = os.path.join(tmp, "return.mp4")
            dst = os.path.join(tmp, "out.mp4")
            # 20 frames at 10 fps. A white box sits on the left on frame 0 and
            # frame 15, and on the right on every other frame.
            _ffmpeg(
                "-f", "lavfi", "-i", "color=c=black:s=160x90:r=10",
                "-f", "lavfi", "-i", "sine=frequency=330:sample_rate=44100",
                "-vf",
                "format=yuv444p,geq="
                "lum='if(eq(N,0)+eq(N,15),"
                "if(between(X,8,35)*between(Y,24,65),235,16),"
                "if(between(X,100,127)*between(Y,24,65),235,16))':"
                "cb=128:cr=128,format=yuv420p",
                "-frames:v", "20",
                "-shortest",
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "ultrafast", "-crf", "8",
                "-c:a", "aac",
                src,
            )
            src_info = loop.probe_video(src, count_frames=True)
            self.assertEqual(src_info.nb_frames, 20)
            self.assertGreaterEqual(src_info.audio_streams, 1)

            cut = loop.make_bestcut_loop(src, dst, min_ratio=0.5, crf=18, preset="ultrafast")
            self.assertEqual(cut, 15)
            out = loop.probe_video(dst, count_frames=True)
            self.assertEqual(out.nb_frames, 15)
            self.assertEqual(out.audio_streams, 0)
            self.assertEqual((out.width, out.height), (160, 90))
            self.assertAlmostEqual(out.duration, 15 / 10, delta=0.15)

    def test_xfade_and_pingpong_strip_audio(self) -> None:
        with tempfile.TemporaryDirectory(prefix="seamless loop ") as tmp:
            src = os.path.join(tmp, "clip.mp4")
            _ffmpeg(
                "-f", "lavfi", "-i", "testsrc=size=160x90:rate=10:duration=4",
                "-f", "lavfi", "-i", "sine=frequency=220:sample_rate=44100:duration=4",
                "-shortest",
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "ultrafast",
                "-c:a", "aac",
                src,
            )
            src_info = loop.probe_video(src, count_frames=True)
            self.assertGreaterEqual(src_info.audio_streams, 1)

            xfade_dst = os.path.join(tmp, "xfade.mp4")
            loop.make_xfade_loop(src, xfade_dst, xfade_s=1.2, crf=18, preset="ultrafast")
            xfade = loop.probe_video(xfade_dst, count_frames=True)
            self.assertEqual(xfade.audio_streams, 0)
            self.assertGreater(xfade.nb_frames, 0)
            self.assertLess(xfade.duration, src_info.duration - 0.5)

            ping_dst = os.path.join(tmp, "ping.mp4")
            loop.make_pingpong_loop(src, ping_dst, crf=18, preset="ultrafast")
            ping = loop.probe_video(ping_dst, count_frames=True)
            self.assertEqual(ping.audio_streams, 0)
            self.assertGreater(ping.nb_frames, src_info.nb_frames)
            self.assertGreater(ping.duration, src_info.duration)

    def test_cli_trimlast_accepts_paths_with_spaces(self) -> None:
        with tempfile.TemporaryDirectory(prefix="seamless loop ") as tmp:
            raw = os.path.join(tmp, "raw clips")
            out = os.path.join(tmp, "out clips")
            os.makedirs(raw)
            src = os.path.join(raw, "Wall 01.mp4")
            _ffmpeg(
                "-f", "lavfi", "-i", "testsrc=size=160x90:rate=10",
                "-f", "lavfi", "-i", "sine=frequency=440:sample_rate=44100",
                "-frames:v", "8",
                "-shortest",
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "ultrafast",
                "-c:a", "aac",
                src,
            )
            script = os.path.join(os.path.dirname(os.path.abspath(__file__)), "make_seamless_loop.py")
            proc = subprocess.run(
                [
                    sys.executable,
                    script,
                    "--in-dir", raw,
                    "--out-dir", out,
                    "--mode", "trimlast",
                    "--preset", "ultrafast",
                    "--crf", "18",
                ],
                text=True,
                capture_output=True,
                stdin=subprocess.DEVNULL,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            dst = os.path.join(out, "Wall 01_loop_silent.mp4")
            self.assertTrue(os.path.isfile(dst))
            info = loop.probe_video(dst, count_frames=True)
            self.assertEqual(info.nb_frames, 7)
            self.assertEqual(info.audio_streams, 0)
            self.assertAlmostEqual(info.duration, 7 / 10, delta=0.15)


if __name__ == "__main__":
    unittest.main()
