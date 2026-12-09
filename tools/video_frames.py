#!/usr/bin/env python3
"""Turn reference videos (screen recordings, clips) into stills the board read can use. Needs ffmpeg.

Usage: python3 video_frames.py <outdir> <video> [<video> ...] [--frames N] [--width PX]

Per video it takes N frames (default 8) spread evenly over the clip, scaled to PX wide (default 1280), named
v<n>-<k>.jpg, and writes INDEX.md (video, duration, frame times). A video is ONE reference: read its frames
together, and note what moves (method/board-read.md, "motion"). Without ffmpeg it says so and exits 2; ask the
user for screenshots instead.
"""
from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path


def duration(video: Path) -> float:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                          str(video)], capture_output=True, text=True, check=True).stdout.strip()
    return float(out)


def main(argv: list) -> int:
    frames, width = 8, 1280
    for flag in ("--frames", "--width"):
        if flag in argv:
            i = argv.index(flag)
            value = int(argv[i + 1])
            del argv[i:i + 2]
            if flag == "--frames":
                frames = value
            else:
                width = value
    if len(argv) < 2:
        print(__doc__)
        return 2
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        print("video_frames: ffmpeg is not installed; ask the user for screenshots of the moments they like")
        return 2
    out = Path(argv[0])
    out.mkdir(parents=True, exist_ok=True)
    index = ["# Video references", "", "| ref | video | seconds | frames at |", "|---|---|---|---|"]
    for n, name in enumerate(argv[1:], start=1):
        video = Path(name)
        length = duration(video)
        times = [round(length * (k + 0.5) / frames, 2) for k in range(frames)]
        for k, t in enumerate(times, start=1):
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(video), "-frames:v", "1",
                            "-vf", f"scale={width}:-2", "-q:v", "3", str(out / f"v{n}-{k}.jpg")], check=True)
        index.append(f"| v{n} | {video.name} | {length:.1f} | {', '.join(str(t) for t in times)} |")
    (out / "INDEX.md").write_text("\n".join(index) + "\n", encoding="utf-8")
    print(f"video_frames: {len(argv) - 1} video(s), {frames} frames each -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
