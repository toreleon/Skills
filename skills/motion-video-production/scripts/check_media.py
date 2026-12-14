"""Check a constant-rate delivery file and optionally extract a frame-accurate review strip."""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import subprocess


def review_frames(total, contacts):
    frames = {0, total - 1}
    if total < 1:
        raise ValueError("No decoded frames")
    for n in contacts:
        if not 0 <= n < total:
            raise ValueError(f"Frame {n} outside 0..{total - 1}")
        frames.update(i for i in (n - 1, n, n + 1) if 0 <= i < total)
    return sorted(frames)


def check(streams, fps, frames, size, audio):
    video = next((v for v in streams if v["codec_type"] == "video"), None)
    if not video:
        raise ValueError("No video stream")
    rate = Fraction(video["avg_frame_rate"])
    if rate != fps:
        raise ValueError(f"Expected {fps} fps, found {rate}")
    actual = int(video["nb_read_frames"])
    if actual != frames:
        raise ValueError(f"Expected {frames} frames, decoded {actual}")
    dims = f"{video['width']}x{video['height']}"
    if size and size != dims:
        raise ValueError(f"Expected {size}, found {dims}")
    track = next((v for v in streams if v["codec_type"] == "audio"), None)
    if audio and not track:
        raise ValueError("Missing audio track")
    if audio:
        for field, expected in (("start_time", float(video.get("start_time", 0))),
                                ("duration", float(frames / fps))):
            if field not in track or abs(float(track[field]) - expected) > float(1 / fps):
                raise ValueError(f"Check audio {field} against {expected:.4f} s")
    return dims


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--fps", required=True, type=Fraction)
    parser.add_argument("--frames", required=True, type=int)
    parser.add_argument("--size")
    parser.add_argument("--audio", action="store_true")
    parser.add_argument("--contact", type=int, action="append", default=[])
    parser.add_argument("--sheet", type=Path)
    args = parser.parse_args()
    if args.fps <= 0:
        parser.error("fps must be positive")
    src = str(args.file.resolve())
    try:
        picks = review_frames(args.frames, args.contact)
        probe = subprocess.check_output(["ffprobe", "-v", "error", "-count_frames",
            "-show_streams", "-of", "json", src])
        dims = check(json.loads(probe)["streams"], args.fps, args.frames, args.size, args.audio)
        subprocess.run(["ffmpeg", "-v", "error", "-xerror", "-i", src, "-f", "null", "-"], check=True)
        if args.sheet:
            expr = "+".join(f"eq(n,{n})" for n in picks)
            cols = min(5, len(picks))
            rows = (len(picks) + cols - 1) // cols
            filters = f"select='{expr}',scale=360:-2,tile={cols}x{rows}"
            subprocess.run(["ffmpeg", "-n", "-v", "error", "-i", src, "-vf", filters,
                            "-frames:v", "1", "-q:v", "2", str(args.sheet.resolve())], check=True)
    except (OSError, ValueError, KeyError, ZeroDivisionError, subprocess.CalledProcessError) as err:
        parser.error(str(err))
    print(f"{args.file.name} | {dims} | {args.frames} frames at {args.fps} fps | review {picks}")


if __name__ == "__main__":
    main()
