"""Inspect an inclusive 1-based trim without editing footage or approving a take."""
import argparse
import json


def window(total, first, length, timeline, events):
    last = first + length - 1
    if min(total, first, length, timeline) < 1 or last > total:
        raise ValueError("requested window is outside the decoded take")
    mapped = []
    for name, start, end in events:
        if not name.strip() or not 1 <= start <= end <= total:
            raise ValueError("invalid source event: " + name)
        inside = first <= start and end <= last
        mapped.append(dict(name=name, source=[start, end], retained=inside,
                           edit=[start-first+1, end-first+1] if inside else None,
                           timeline=[timeline+start-first, timeline+end-first] if inside else None))
    return dict(source=[first, last], removed_head=first-1, removed_tail=total-last,
                timeline=[timeline, timeline+length-1], events=mapped,
                coverage=("UNVERIFIED" if not mapped else
                          "COVERED" if all(e["retained"] for e in mapped) else "CLIPPED"))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for arg in ("total", "first", "length", "timeline"):
        p.add_argument("--"+arg, type=int, required=True)
    p.add_argument("--event", nargs=3, action="append", default=[], metavar=("NAME", "FROM", "TO"))
    args = p.parse_args()
    try:
        result = window(args.total, args.first, args.length, args.timeline,
                        [(name, int(a), int(b)) for name, a, b in args.event])
    except ValueError as error:
        p.error(str(error))
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return {"COVERED": 0, "CLIPPED": 1, "UNVERIFIED": 3}[result["coverage"]]


if __name__ == "__main__":
    raise SystemExit(main())
