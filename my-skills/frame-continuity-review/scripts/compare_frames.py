"""Create visual evidence for one shot. Requires Pillow."""
import argparse
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageOps


def read(path):
    with Image.open(path) as source:
        return ImageOps.exif_transpose(source).convert("RGB")


def pair(left, right, title, destination, preview=False):
    left, right = left.copy(), right.copy()
    if preview:
        for item in (left, right):
            item.thumbnail((900, 650), Image.Resampling.LANCZOS)
    page = Image.new("RGB", (left.width + right.width, max(left.height, right.height) + 24), "white")
    labels = ImageDraw.Draw(page)
    labels.text((6, 4), title, fill="black")
    labels.text((left.width + 6, 4), "Candidate", fill="black")
    page.paste(left, (0, 24))
    page.paste(right, (left.width, 24))
    page.save(destination)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("room", "pose", "candidate", "out"):
        parser.add_argument("--" + key, type=Path, required=True)
    parser.add_argument("--roi", action="append", default=[], metavar="L,T,R,B")
    args = parser.parse_args()
    room, pose, candidate = map(read, (args.room, args.pose, args.candidate))
    print("Source sizes (room, pose, candidate):", room.size, pose.size, candidate.size)
    for im in (room, pose):
        if im.width * candidate.height != candidate.width * im.height:
            parser.error("Aspect ratios differ. Supply explicitly prepared comparison copies.")
    room, pose = [im.resize(candidate.size, Image.Resampling.LANCZOS) for im in (room, pose)]
    boxes = []
    for spec in args.roi:
        try:
            l, t, r, b = map(int, spec.split(","))
        except ValueError:
            parser.error("ROI requires four integer coordinates")
        if not (0 <= l < r <= candidate.width and 0 <= t < b <= candidate.height):
            parser.error("ROI outside candidate bounds")
        boxes.append((l, t, r, b))
    args.out.mkdir(parents=True, exist_ok=False)
    pair(room, candidate, "Room reference", args.out / "room_pair.png", True)
    pair(pose, candidate, "Pose reference", args.out / "pose_pair.png", True)
    diff = ImageChops.difference(room, candidate)
    diff.save(args.out / "difference.png")
    for index, box in enumerate(boxes, 1):
        pair(room.crop(box), candidate.crop(box), "Reference ROI", args.out / f"roi_{index}.png")
    views = [x.copy() for x in (room, candidate)]
    for view in views:
        view.thumbnail((960, 640), Image.Resampling.LANCZOS)
    views[0].save(args.out / "blink.gif", save_all=True, append_images=views[1:], duration=750, loop=0)


if __name__ == "__main__":
    main()
