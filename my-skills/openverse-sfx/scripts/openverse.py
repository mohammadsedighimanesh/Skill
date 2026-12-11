#!/usr/bin/env python3
"""Search the Openverse audio API (Freesound, CC0 only) and download one result with a provenance file.
Standard library only. Nothing is downloaded by `search`."""
import argparse, json, os, re, sys, urllib.parse, urllib.request

API = "https://api.openverse.org/v1/audio/"
UA = {"User-Agent": "openverse-sfx-skill/1.0"}


def call(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        return json.loads(r.read())


def search(q, n):
    # source and license are fixed on purpose: Freesound + CC0 only
    p = {"q": q, "source": "freesound", "license": "cc0", "page_size": min(max(n, 1), 20)}
    return call(API + "?" + urllib.parse.urlencode(p))["results"]


def show(rs):
    print(f"{'#':>2}  {'title':44.44} {'creator':16.16} {'sec':>6} {'KB':>6}  link")
    for i, r in enumerate(rs, 1):
        print(f"{i:>2}  {r['title']:44.44} {str(r.get('creator')):16.16} {(r.get('duration') or 0) / 1000:6.1f} "
              f"{(r.get('filesize') or 0) / 1024:6.0f}  {r['foreign_landing_url']}")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search"); s.add_argument("q"); s.add_argument("--max", type=int, default=10)
    g = sub.add_parser("get"); g.add_argument("q", nargs="?"); g.add_argument("--pick", type=int); g.add_argument("--id")
    g.add_argument("--max", type=int, default=10); g.add_argument("--out", default="sounds")
    a = ap.parse_args()
    if a.cmd == "search":
        show(search(a.q, a.max)); return
    if a.id:
        r = call(API + a.id + "/")
        if r.get("license") != "cc0" or r.get("source") != "freesound":
            sys.exit(f"refused: licence={r.get('license')} source={r.get('source')} (only Freesound CC0)")
    else:
        if not (a.q and a.pick):
            sys.exit("give a search word and --pick N, or --id")
        rs = search(a.q, a.max)
        if not 1 <= a.pick <= len(rs):
            sys.exit("pick out of range")
        r = rs[a.pick - 1]
    os.makedirs(a.out, exist_ok=True)
    name = re.sub(r"[^A-Za-z0-9._-]+", "_", r["title"]).strip("_")[:60] or "sound"
    path = os.path.join(a.out, f"{name}.{r.get('filetype') or 'mp3'}")
    with open(path, "wb") as f:
        f.write(urllib.request.urlopen(urllib.request.Request(r["url"], headers=UA), timeout=60).read())
    prov = {k: r.get(k) for k in ("id", "title", "creator", "creator_url", "license", "license_version", "license_url",
                                  "source", "foreign_landing_url", "url", "attribution", "duration", "filetype")}
    prov["note"] = "Freesound preview file via Openverse; CC0, no attribution required"
    json.dump(prov, open(path + ".source.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("saved", path, "+ .source.json")


if __name__ == "__main__":
    main()
