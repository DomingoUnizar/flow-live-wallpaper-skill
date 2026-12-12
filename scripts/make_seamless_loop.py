#!/usr/bin/env python3
"""
Local FFmpeg post-processor for Google Flow live wallpapers.

First-and-last-frame clips (the same still in both the start frame and the
end frame) already begin and end on the same picture. The default mode strips
the audio and drops the duplicated final frame so the loop does not hold that
picture for two frames.

Usage (Windows or macOS/Linux; FFmpeg must be on PATH):

  python scripts/make_seamless_loop.py --in-dir raw --out-dir output
  python scripts/make_seamless_loop.py --in-dir raw --out-dir output --mode bestcut
  python scripts/make_seamless_loop.py --in-dir raw --out-dir output --mode xfade --xfade 1.2
  python scripts/make_seamless_loop.py --in-dir raw --out-dir output --mode pingpong
  python scripts/make_seamless_loop.py --self-check

On Windows, `py -3 scripts\\make_seamless_loop.py` is the same entry point.
Paths with spaces are passed as arguments, never through a shell.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile


class VideoInfo:
    def __init__(
        self,
        nb_frames: int,
        fps: float,
        fps_rational: str,
        width: int,
        height: int,
        duration: float,
        audio_streams: int,
    ) -> None:
        self.nb_frames = nb_frames
        self.fps = fps
        self.fps_rational = fps_rational
        self.width = width
        self.height = height
        self.duration = duration
        self.audio_streams = audio_streams


def require_tools() -> None:
    missing = [name for name in ("ffmpeg", "ffprobe") if shutil.which(name) is None]
    if missing:
        raise SystemExit(
            "Missing on PATH: "
            + ", ".join(missing)
            + ". Install FFmpeg (ffmpeg and ffprobe) and retry."
        )


def run_cmd(cmd: list[str], cwd: str | None = None) -> subprocess.CompletedProcess[str]:
    try:
        proc = subprocess.run(
            cmd,
            cwd=cwd,
            text=True,
            capture_output=True,
            stdin=subprocess.DEVNULL,
        )
    except FileNotFoundError as exc:
        raise RuntimeError(
            f"Could not run {cmd[0]!r}. Install FFmpeg and make sure it is on PATH."
        ) from exc
    if proc.returncode != 0:
        detail = (proc.stderr or proc.stdout or "").strip()
        tail = detail[-4000:]
        raise RuntimeError(f"Command failed ({proc.returncode}): {' '.join(cmd)}\n{tail}")
    return proc


def _rate_rational(stream: dict) -> str:
    for key in ("r_frame_rate", "avg_frame_rate"):
        raw = str(stream.get(key) or "")
        if "/" in raw:
            num, den = raw.split("/", 1)
            if num not in ("", "0") and den not in ("", "0"):
                return f"{num}/{den}"
        elif raw not in ("", "0", "N/A"):
            return raw
    return "24/1"


def _rate_float(rational: str) -> float:
    if "/" in rational:
        num, den = rational.split("/", 1)
        return float(num) / float(den)
    return float(rational)


def _parse_int(value: object) -> int | None:
    if value is None:
        return None
    text = str(value)
    if text in ("", "N/A"):
        return None
    try:
        return int(text)
    except ValueError:
        return None


def probe_video(path: str, count_frames: bool = False) -> VideoInfo:
    cmd = ["ffprobe", "-v", "error", "-of", "json", "-show_streams", "-show_format"]
    if count_frames:
        cmd.insert(1, "-count_frames")
    cmd.append(path)
    proc = run_cmd(cmd)
    data = json.loads(proc.stdout or "{}")
    streams = data.get("streams") or []
    video = next((s for s in streams if s.get("codec_type") == "video"), None)
    if video is None:
        raise RuntimeError(f"No video stream in {path}")
    audio_streams = sum(1 for s in streams if s.get("codec_type") == "audio")
    fps_rational = _rate_rational(video)
    if count_frames:
        nb = _parse_int(video.get("nb_read_frames"))
        if nb is None:
            nb = _parse_int(video.get("nb_frames"))
    else:
        nb = _parse_int(video.get("nb_frames"))
        if nb is None:
            return probe_video(path, count_frames=True)
    if nb is None or nb < 1:
        raise RuntimeError(f"Could not read a video frame count from {path}")
    duration = float((data.get("format") or {}).get("duration") or 0.0)
    return VideoInfo(
        nb_frames=nb,
        fps=_rate_float(fps_rational),
        fps_rational=fps_rational,
        width=int(video.get("width") or 0),
        height=int(video.get("height") or 0),
        duration=duration,
        audio_streams=audio_streams,
    )


def probe_duration(path: str) -> float:
    return probe_video(path, count_frames=False).duration


def _parse_signalstats(path: str) -> list[float]:
    """Sum of Y/U/V averages from an ffmpeg signalstats metadata dump.

    The dump is one block per frame. On a `blend=difference` picture, a lower
    sum means that frame is closer to the reference.
    """
    scores: list[float] = []
    y = u = v = None

    def flush() -> None:
        nonlocal y, u, v
        if y is None:
            return
        scores.append(float(y) + float(u or 0) + float(v or 0))
        y = u = v = None

    frame_re = re.compile(r"^frame:\d+")
    with open(path, encoding="utf-8", errors="replace") as handle:
        for line in handle:
            line = line.strip()
            if frame_re.match(line):
                flush()
                continue
            if "signalstats.YAVG=" in line:
                y = line.split("=", 1)[1]
            elif "signalstats.UAVG=" in line:
                u = line.split("=", 1)[1]
            elif "signalstats.VAVG=" in line:
                v = line.split("=", 1)[1]
        flush()
    if not scores:
        raise RuntimeError(f"No signalstats scores were written to {path}")
    return scores


def frame_difference_scores(src: str) -> list[float]:
    """Per-frame difference against frame 0, using ffmpeg only (no numpy).

    Frame 0 is exported to a PNG inside a temp directory. The stats file uses
    a relative name in that directory so a Windows drive-letter colon never
    has to be escaped inside the filtergraph.
    """
    info = probe_video(src, count_frames=True)
    src_abs = os.path.abspath(src)
    with tempfile.TemporaryDirectory(prefix="seamless-") as tmp:
        frame0 = os.path.join(tmp, "frame0.png")
        run_cmd(
            [
                "ffmpeg", "-y", "-nostdin", "-hide_banner", "-loglevel", "error",
                "-i", src_abs,
                "-frames:v", "1",
                frame0,
            ]
        )
        stats_name = "stats.txt"
        fc = (
            "[0:v]format=yuv420p,setpts=PTS-STARTPTS[s];"
            f"[1:v]fps={info.fps_rational},format=yuv420p,setpts=PTS-STARTPTS[r];"
            "[s][r]blend=all_mode=difference:shortest=1,signalstats,"
            f"metadata=print:file={stats_name}"
        )
        run_cmd(
            [
                "ffmpeg", "-y", "-nostdin", "-hide_banner", "-loglevel", "error",
                "-i", src_abs,
                "-loop", "1",
                "-i", "frame0.png",
                "-filter_complex", fc,
                "-an",
                "-f", "null",
                "-",
            ],
            cwd=tmp,
        )
        scores = _parse_signalstats(os.path.join(tmp, stats_name))
    if len(scores) != info.nb_frames:
        raise RuntimeError(
            f"Difference scan produced {len(scores)} scores for "
            f"{info.nb_frames} frames in {src}"
        )
    return scores


def choose_cut_index(scores: list[float], min_ratio: float) -> int:
    """Index of the later frame most similar to frame 0.

    The returned index is exclusive: keep frames ``[0, index)``. Frame 0 is
    ignored because it matches itself. Frames before ``min_ratio`` of the clip
    are ignored so the near-duplicate frames at the start are not selected.
    Exact ties keep the latest index, which preserves the longer loop.
    """
    if len(scores) < 2:
        raise RuntimeError("Need at least 2 frames to choose a loop cut")
    if not 0.0 <= min_ratio < 1.0:
        raise RuntimeError("--bestcut-min-ratio must be >= 0 and < 1")
    min_index = int(len(scores) * min_ratio)
    if min_index < 1:
        min_index = 1
    if min_index >= len(scores):
        raise RuntimeError("bestcut search window is empty; lower --bestcut-min-ratio")
    window = scores[min_index:]
    best = min(window)
    offset = len(window) - 1 - window[::-1].index(best)
    return min_index + offset


def encode_trimmed(src: str, dst: str, end_exclusive: int, crf: int, preset: str) -> None:
    """Keep frames ``[0, end_exclusive)``, drop audio, write H.264."""
    if end_exclusive < 1:
        raise RuntimeError(f"Refusing to write an empty video from {src}")
    vf = f"select='lt(n,{end_exclusive})',setpts=N/FRAME_RATE/TB,format=yuv420p"
    run_cmd(
        [
            "ffmpeg", "-y", "-nostdin", "-hide_banner", "-loglevel", "error",
            "-i", src,
            "-vf", vf,
            "-an",
            "-c:v", "libx264",
            "-preset", preset,
            "-crf", str(crf),
            "-pix_fmt", "yuv420p",
            "-movflags", "+faststart",
            "-fps_mode", "cfr",
            dst,
        ]
    )


def endpoint_difference(src: str, last_index: int) -> float:
    """Difference between frame 0 and one later frame. Lower means closer."""
    if last_index < 1:
        raise RuntimeError("endpoint_difference needs a frame after frame 0")
    src_abs = os.path.abspath(src)
    with tempfile.TemporaryDirectory(prefix="seamless-") as tmp:
        fc = (
            "[0:v]split[v0][v1];"
            "[v0]select='eq(n,0)',setpts=PTS-STARTPTS,format=yuv420p[a];"
            f"[v1]select='eq(n,{last_index})',setpts=PTS-STARTPTS,format=yuv420p[b];"
            "[a][b]blend=all_mode=difference,signalstats,metadata=print:file=stats.txt"
        )
        run_cmd(
            [
                "ffmpeg", "-y", "-nostdin", "-hide_banner", "-loglevel", "error",
                "-i", src_abs,
                "-filter_complex", fc,
                "-frames:v", "1",
                "-an",
                "-f", "null",
                "-",
            ],
            cwd=tmp,
        )
        scores = _parse_signalstats(os.path.join(tmp, "stats.txt"))
    if len(scores) != 1:
        raise RuntimeError(f"Endpoint compare produced {len(scores)} scores for {src}")
    return scores[0]


def make_trimlast_loop(src: str, dst: str, crf: int = 16, preset: str = "slow") -> float:
    """Drop the final frame and strip audio.

    First-and-last-frame generations write the shared still as both frame 0
    and the last frame. Playing that file on a loop shows the still twice.
    Returns the difference score of the dropped frame against frame 0
    (lower means it really was a duplicate).
    """
    info = probe_video(src, count_frames=True)
    if info.nb_frames < 2:
        raise RuntimeError(f"{src} has only {info.nb_frames} frame; nothing to trim")
    endpoint = endpoint_difference(src, info.nb_frames - 1)
    encode_trimmed(src, dst, info.nb_frames - 1, crf=crf, preset=preset)
    print(f"  endpoint difference (last frame vs frame 0): {endpoint:.2f}")
    # Identical frames score ~0. A full-frame change on the synthetic fixture
    # scores ~30. 18 is a heuristic for "this end frame was not the same still".
    if endpoint > 18.0:
        print(
            "  warning: the last frame still looks different from frame 0. "
            "trimlast only removes a duplicated end frame. If this clip was "
            "generated without an end frame, re-run with --mode bestcut, or "
            "regenerate it with the same image in both frame slots. "
            "xfade ghosts moving subjects and is a last resort.",
            file=sys.stderr,
        )
    return endpoint


def make_bestcut_loop(
    src: str,
    dst: str,
    min_ratio: float = 0.5,
    crf: int = 16,
    preset: str = "slow",
) -> int:
    """Trim at the later frame most similar to frame 0, then strip audio.

    Fallback for clips that were generated from a start frame only, so the
    last frame is not a copy of the first. The cut is exclusive: the chosen
    frame becomes what the loop jumps back to (frame 0), and is not repeated.
    """
    scores = frame_difference_scores(src)
    cut = choose_cut_index(scores, min_ratio)
    if cut < 2:
        raise RuntimeError(
            f"bestcut chose frame {cut}, which would leave fewer than 2 frames. "
            "Lower --bestcut-min-ratio or use another mode."
        )
    best = scores[cut]
    print(
        f"  bestcut: keep frames 0..{cut - 1} of {len(scores)} "
        f"(most similar later frame is {cut}, score {best:.2f}; "
        f"frame 0 self-score {scores[0]:.2f})"
    )
    if best > max(12.0, scores[0] + 10.0):
        print(
            "  warning: the closest later frame is still far from frame 0. "
            "The join will jump. Regenerate with the same image as the end "
            "frame, or use --mode pingpong when a reversal is acceptable. "
            "xfade ghosts moving subjects.",
            file=sys.stderr,
        )
    encode_trimmed(src, dst, cut, crf=crf, preset=preset)
    return cut


def make_xfade_loop(
    src: str,
    dst: str,
    xfade_s: float = 1.2,
    crf: int = 16,
    preset: str = "slow",
) -> None:
    """Crossfade the tail over the opening.

    This blends two different moments. Butterflies, petals, leaves, and other
    moving subjects appear twice, semi-transparent, at the seam. Keep it for
    nearly static clips (a glow, a mist) when bestcut cannot find a return.
    """
    dur = probe_duration(src)
    if dur <= xfade_s * 2.5:
        xfade_s = max(0.4, round(dur * 0.15, 2))

    offset = max(0.1, dur - 2.0 * xfade_s)
    fc = (
        f"[0:v]split=2[v1][v2];"
        f"[v1]trim=start={xfade_s:.3f}:end={dur:.3f},setpts=PTS-STARTPTS[main];"
        f"[v2]trim=start=0:end={xfade_s:.3f},setpts=PTS-STARTPTS[head];"
        f"[main][head]xfade=transition=fade:duration={xfade_s:.3f}:offset={offset:.3f},format=yuv420p[out]"
    )
    run_cmd(
        [
            "ffmpeg", "-y", "-nostdin", "-hide_banner", "-loglevel", "error",
            "-i", src,
            "-filter_complex", fc,
            "-map", "[out]",
            "-an",
            "-c:v", "libx264", "-preset", preset, "-crf", str(crf),
            "-movflags", "+faststart",
            dst,
        ]
    )


def make_pingpong_loop(src: str, dst: str, crf: int = 16, preset: str = "slow") -> None:
    """Forward + reversed playback. One frame is trimmed at the turnaround.

    Use this when a reversal is acceptable (breathing, a sway, a pulse).
    A reversed butterfly or a blink that opens backwards reads as wrong.
    """
    fc = (
        "[0:v]split=2[fwd][rev_in];"
        "[rev_in]reverse,trim=start_frame=1,setpts=PTS-STARTPTS[rev];"
        "[fwd][rev]concat=n=2:v=1:a=0,format=yuv420p[out]"
    )
    run_cmd(
        [
            "ffmpeg", "-y", "-nostdin", "-hide_banner", "-loglevel", "error",
            "-i", src,
            "-filter_complex", fc,
            "-map", "[out]",
            "-an",
            "-c:v", "libx264", "-preset", preset, "-crf", str(crf),
            "-movflags", "+faststart",
            dst,
        ]
    )


def list_mp4s(folder: str) -> list[str]:
    if not os.path.isdir(folder):
        raise RuntimeError(f"Input folder does not exist: {folder}")
    found = []
    for name in os.listdir(folder):
        path = os.path.join(folder, name)
        if name.lower().endswith(".mp4") and os.path.isfile(path):
            found.append(path)
    return sorted(found)


def _print_result(dst: str) -> None:
    info = probe_video(dst, count_frames=False)
    mb = os.path.getsize(dst) / (1024 * 1024)
    print(
        f"  OK: {dst} ({mb:.2f} MB, {info.duration:.2f}s, "
        f"{info.width}x{info.height}, audio_streams={info.audio_streams})"
    )


def process_file(
    src: str,
    dst: str,
    mode: str,
    xfade_s: float,
    crf: int,
    preset: str,
    bestcut_min_ratio: float,
) -> None:
    if mode == "trimlast":
        make_trimlast_loop(src, dst, crf=crf, preset=preset)
    elif mode == "bestcut":
        make_bestcut_loop(src, dst, min_ratio=bestcut_min_ratio, crf=crf, preset=preset)
    elif mode == "pingpong":
        make_pingpong_loop(src, dst, crf=crf, preset=preset)
    elif mode == "xfade":
        make_xfade_loop(src, dst, xfade_s=xfade_s, crf=crf, preset=preset)
    else:
        raise RuntimeError(f"Unknown mode {mode}")
    _print_result(dst)


def run_self_check() -> int:
    import unittest

    start = os.path.dirname(os.path.abspath(__file__))
    suite = unittest.defaultTestLoader.discover(start, pattern="test_make_seamless_loop.py")
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    return 0 if result.wasSuccessful() else 1


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description=(
            "Strip audio and build a looping live wallpaper from raw Flow clips. "
            "Default mode is trimlast, for clips generated with the same image "
            "as both the first and the last frame."
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "modes:\n"
            "  trimlast   (default) drop the duplicated final frame; no crossfade\n"
            "  bestcut    cut where a later frame best matches frame 0 (no end frame)\n"
            "  xfade      crossfade tail into head; ghosts moving subjects; last resort\n"
            "  pingpong   play forward then reversed\n"
            "\n"
            "examples:\n"
            "  python scripts/make_seamless_loop.py --in-dir raw --out-dir output\n"
            "  python scripts/make_seamless_loop.py --mode bestcut\n"
            "  python scripts/make_seamless_loop.py --mode xfade --xfade 1.2\n"
            "  python scripts/make_seamless_loop.py --self-check\n"
        ),
    )
    ap.add_argument("--in-dir", default="raw", help="Folder of raw .mp4 clips (default: raw)")
    ap.add_argument("--out-dir", default="output", help="Folder for silent loops (default: output)")
    ap.add_argument(
        "--mode",
        choices=["trimlast", "bestcut", "xfade", "pingpong"],
        default="trimlast",
        help="Loop mode (default: trimlast)",
    )
    ap.add_argument("--xfade", type=float, default=1.2, help="Crossfade seconds for --mode xfade")
    ap.add_argument("--crf", type=int, default=16, help="H.264 CRF (lower is higher quality)")
    ap.add_argument(
        "--preset",
        default="slow",
        help="libx264 preset (default: slow). Tests use a faster preset.",
    )
    ap.add_argument(
        "--bestcut-min-ratio",
        type=float,
        default=0.5,
        help="bestcut ignores frames before this fraction of the clip (default: 0.5)",
    )
    ap.add_argument(
        "--self-check",
        action="store_true",
        help="Generate a synthetic clip with ffmpeg and verify trimlast, bestcut, xfade, and pingpong",
    )
    args = ap.parse_args(argv)

    require_tools()
    if args.self_check:
        return run_self_check()

    if args.mode == "xfade":
        print(
            "warning: xfade blends the ending over the opening. Moving subjects "
            "(butterflies, petals, leaves, snow, embers) show up twice, "
            "semi-transparent, at the seam. Use it only as a last resort on "
            "nearly static clips.",
            file=sys.stderr,
        )

    os.makedirs(args.out_dir, exist_ok=True)
    try:
        clips = list_mp4s(args.in_dir)
    except RuntimeError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    if not clips:
        print(f"No .mp4 files found in {args.in_dir}", file=sys.stderr)
        return 1

    failures = 0
    for src in clips:
        base = os.path.splitext(os.path.basename(src))[0]
        dst = os.path.join(args.out_dir, f"{base}_loop_silent.mp4")
        print(f"Processing {os.path.basename(src)} -> {os.path.basename(dst)} ({args.mode})...")
        try:
            process_file(
                src,
                dst,
                mode=args.mode,
                xfade_s=args.xfade,
                crf=args.crf,
                preset=args.preset,
                bestcut_min_ratio=args.bestcut_min_ratio,
            )
        except RuntimeError as exc:
            failures += 1
            print(f"  FAILED: {exc}", file=sys.stderr)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
