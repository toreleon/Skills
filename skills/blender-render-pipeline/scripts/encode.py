"""Encode a checked, contiguous sequence of opaque PNGs. Requires FFmpeg and FFprobe."""
import argparse
from pathlib import Path
import struct
import subprocess
from fractions import Fraction
import json


def inspect(folder, first, last):
    if first < 0 or last < first:
        raise ValueError("Invalid inclusive range")
    size = None
    for i in range(first, last+1):
        path = folder / f"{i:04d}.png"
        with path.open("rb") as src:
            header = src.read(24)
        if len(header) != 24 or not header.startswith(b"\x89PNG\r\n\x1a\n") or header[12:16] != b"IHDR":
            raise ValueError(f"Invalid PNG header at {path}")
        dims = struct.unpack(">II", header[16:24])
        if min(dims) == 0 or any(x % 2 for x in dims) or (size and dims != size):
            raise ValueError(f"Invalid or inconsistent 4:2:0 dimensions at {path}")
        size = dims
    return size


def encode(folder, output, first, last, fps, audio=None):
    if fps <= 0 or output.suffix.lower() != ".mp4":
        raise ValueError("Use positive fps and an MP4 destination")
    dims = inspect(folder, first, last)
    count = last-first+1
    duration = count/fps
    args = ["ffmpeg", "-v", "error", "-xerror", "-n", "-framerate", str(fps),
            "-start_number", str(first), "-i", str(folder / "%04d.png")]
    if audio:
        args.extend(["-i", str(audio), "-map", "0:v", "-map", "1:a:0",
                     "-af", "apad", "-c:a", "aac", "-b:a", "192k"])
    args.extend(["-t", f"{float(duration):.9f}", "-c:v", "libx264", "-crf", "17",
                 "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(output)])
    subprocess.run(args, check=True)
    streams = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-count_frames",
                        "-of", "json", "-show_streams", str(output)]))["streams"]
    v = next(s for s in streams if s["codec_type"] == "video")
    if (int(v["nb_read_frames"]) != count or Fraction(v["avg_frame_rate"]) != fps
            or (v["width"], v["height"]) != dims):
        raise ValueError("Decoded video differs from the requested sequence")
    if audio and not any(s["codec_type"] == "audio" and
                         abs(float(s["duration"])-float(duration)) <= 1/float(fps) for s in streams):
        raise ValueError("Check audio duration")
    print(f"{output} | {count} frames | {dims} | {fps} fps")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    p.add_argument("output", type=Path)
    p.add_argument("--first", type=int, default=1)
    p.add_argument("--last", type=int, required=True)
    p.add_argument("--fps", type=Fraction, default=Fraction(24))
    p.add_argument("--audio", type=Path)
    encode(**vars(p.parse_args()))
