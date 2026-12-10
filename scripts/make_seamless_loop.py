#!/usr/bin/env python3
"""
Local FFmpeg post-processor for Google Flow live wallpapers.
Strips audio tracks and converts raw 8s Veo clips into seamless infinite loops
ready for Wallpaper Engine / Lively Wallpaper / desktop live wallpaper apps.

Usage:
  python scripts/make_seamless_loop.py --in-dir raw --out-dir output --xfade 1.2 --mode xfade
"""

import argparse
import glob
import os
import subprocess
import sys


def probe_duration(path: str) -> float:
    out = subprocess.check_output(
        [
            "ffprobe", "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            path,
        ],
        text=True,
    ).strip()
    return float(out)


def make_xfade_loop(src: str, dst: str, xfade_s: float = 1.2, crf: int = 16) -> None:
    """
    True invisible crossfade loop:
      - Body: [xfade_s .. dur - xfade_s]
      - Tail [dur - xfade_s .. dur] crossfades smoothly into Head [0 .. xfade_s]
      - Output duration = dur - xfade_s, with exact seamless continuity at wrap-around!
    """
    dur = probe_duration(src)
    if dur <= xfade_s * 2.5:
        xfade_s = max(0.4, round(dur * 0.15, 2))

    # Split into main segment [xfade_s .. dur] and overlap head [0 .. xfade_s],
    # then xfade the tail of main (at offset = dur - 2*xfade_s) into head!
    offset = max(0.1, dur - 2.0 * xfade_s)
    fc = (
        f"[0:v]split=2[v1][v2];"
        f"[v1]trim=start={xfade_s:.3f}:end={dur:.3f},setpts=PTS-STARTPTS[main];"
        f"[v2]trim=start=0:end={xfade_s:.3f},setpts=PTS-STARTPTS[head];"
        f"[main][head]xfade=transition=fade:duration={xfade_s:.3f}:offset={offset:.3f},format=yuv420p[out]"
    )
    subprocess.run(
        [
            "ffmpeg", "-y", "-loglevel", "error",
            "-i", src,
            "-filter_complex", fc,
            "-map", "[out]",
            "-an",
            "-c:v", "libx264", "-preset", "slow", "-crf", str(crf),
            "-movflags", "+faststart",
            dst,
        ],
        check=True,
    )


def make_pingpong_loop(src: str, dst: str, crf: int = 16) -> None:
    """Forward + reversed boomerang loop with 1-frame trim at turnaround to avoid stutter."""
    fc = (
        "[0:v]split=2[fwd][rev_in];"
        "[rev_in]reverse,trim=start_frame=1,setpts=PTS-STARTPTS[rev];"
        "[fwd][rev]concat=n=2:v=1:a=0,format=yuv420p[out]"
    )
    subprocess.run(
        [
            "ffmpeg", "-y", "-loglevel", "error",
            "-i", src,
            "-filter_complex", fc,
            "-map", "[out]",
            "-an",
            "-c:v", "libx264", "-preset", "slow", "-crf", str(crf),
            "-movflags", "+faststart",
            dst,
        ],
        check=True,
    )


def main():
    ap = argparse.ArgumentParser(description="Strip audio & build seamless looping live wallpapers from raw Flow clips.")
    ap.add_argument("--in-dir", default="raw", help="Folder containing raw downloaded .mp4 clips from Google Flow")
    ap.add_argument("--out-dir", default="output", help="Destination folder for silent seamless loop wallpapers")
    ap.add_argument("--mode", choices=["xfade", "pingpong"], default="xfade", help="Looping mode (default: xfade)")
    ap.add_argument("--xfade", type=float, default=1.2, help="Crossfade duration in seconds for xfade mode")
    ap.add_argument("--crf", type=int, default=16, help="H.264 CRF quality (lower = higher quality, default: 16)")
    args = ap.parse_args()

    os.makedirs(args.out_dir, exist_ok=True)
    clips = sorted(glob.glob(os.path.join(args.in_dir, "*.mp4")))
    if not clips:
        print(f"No .mp4 files found in {args.in_dir}", file=sys.stderr)
        sys.exit(1)

    for src in clips:
        base = os.path.splitext(os.path.basename(src))[0]
        dst = os.path.join(args.out_dir, f"{base}_loop_silent.mp4")
        print(f"Processing {os.path.basename(src)} -> {os.path.basename(dst)} ({args.mode})...")
        if args.mode == "pingpong":
            make_pingpong_loop(src, dst, crf=args.crf)
        else:
            make_xfade_loop(src, dst, xfade_s=args.xfade, crf=args.crf)
        mb = os.path.getsize(dst) / (1024 * 1024)
        new_dur = probe_duration(dst)
        print(f"  OK: {dst} ({mb:.2f} MB, {new_dur:.2f}s, audio=stripped)")


if __name__ == "__main__":
    main()
