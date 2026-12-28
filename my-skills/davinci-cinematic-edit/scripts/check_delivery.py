"""Check one rendered picture stream and total audio channel count."""
import argparse
from fractions import Fraction
import json
import subprocess

def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("file")
    for key in ("width", "height", "fps", "frames", "channels"):
        cli.add_argument(key, type=Fraction if key == "fps" else int)
    args = cli.parse_args()
    result = subprocess.run(["ffprobe", "-v", "error", "-count_frames",
        "-show_streams", "-of", "json", "-i", args.file], capture_output=True)
    if result.returncode or result.stderr:
        raise SystemExit(result.stderr.decode(errors="replace") or "ffprobe failed")
    streams = json.loads(result.stdout)["streams"]
    videos = [s for s in streams if s["codec_type"] == "video"
              and not s.get("disposition", {}).get("attached_pic")]
    if len(videos) != 1:
        raise SystemExit("Expected one video stream")
    v = videos[0]
    actual = dict(width=v["width"], height=v["height"],
        fps=Fraction(v["avg_frame_rate"]), frames=int(v["nb_read_frames"]),
        channels=sum(s["channels"] for s in streams if s["codec_type"] == "audio"))
    errors = [k for k, value in actual.items() if value != getattr(args, k)]
    print(json.dumps({"actual": actual, "mismatch": errors}, default=str))
    return int(bool(errors))

if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, KeyError, ValueError, ZeroDivisionError) as exc:
        raise SystemExit(f"Unable to verify: {exc}")
