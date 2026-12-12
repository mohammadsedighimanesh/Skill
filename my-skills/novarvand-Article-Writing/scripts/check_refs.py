r"""Check that references are real: DOI, title, first author, year, retraction.

  python check_refs.py --refs paper/references.md --report paper/ref_check.md [--text paper/sections]

--refs : .md / .txt / .docx with one reference per line or paragraph, or .bib
--text : optional file or folder; compares in-text citations with the list (numeric [1,3-5] or author-year)
Sends only the reference text to api.crossref.org and doi.org. Standard library only.
OK = the record exists and matches. It does not say that the source supports the sentence: use check_evidence.py.
"""
import argparse, difflib, glob, html, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request, zipfile

DIG = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789")
DOI = re.compile(r'10\.\d{4,9}/[^\s"<>{}|،؛]+', re.I)


def read(p):
    if p.lower().endswith(".docx"):
        x = zipfile.ZipFile(p).read("word/document.xml").decode("utf-8")
        return "\n\n".join(html.unescape(re.sub(r"<[^>]+>", "", q)) for q in re.split(r"</w:p>", x))
    return open(p, encoding="utf-8-sig", errors="replace").read()


def entries(p):
    t = read(p)
    if p.lower().endswith(".bib"):
        out = []
        for b in re.split(r"(?m)^\s*@", t)[1:]:
            if re.match(r"(comment|string|preamble)", b, re.I):
                continue
            f = {k.lower(): re.sub(r"[{}]", "", v).strip().strip('",') for k, v in re.findall(r"(\w+)\s*=\s*(\{(?:[^{}]|\{[^{}]*\})*\}|\"[^\"]*\"|\d+)", b)}
            out.append({"raw": " ".join(f.get(k, "") for k in ("author", "year", "title", "journal", "booktitle")), "doi": f.get("doi", ""), "title": f.get("title", ""), "year": f.get("year", ""), "author": f.get("author", "")})
        return out
    out = []
    for b in re.split(r"\n\s*\n|\n(?=\s*(?:\[?[\d۰-۹]+[\].)]|[-*•])\s)", t):
        b = re.sub(r"\s+", " ", re.sub(r"^\s*(?:\[?[\d۰-۹]+[\].)]|[-*•])\s*", "", b.strip())).strip()
        if len(b) < 25 or b.startswith("#") or not re.search(r"(1[3-9]|20)\d\d", b.translate(DIG)):
            continue
        m = DOI.search(b)
        out.append({"raw": b, "doi": m.group(0) if m else "", "title": "", "year": "", "author": ""})
    return out


def get(url, accept="application/json"):
    for i in range(3):
        try:
            r = urllib.request.Request(url, headers={"User-Agent": "reference-checker/1.0", "Accept": accept})
            return json.loads(urllib.request.urlopen(r, timeout=25).read()), None
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None, "404"
            err = str(e.code)
        except Exception as e:
            err = type(e).__name__
        time.sleep(2 * (i + 1))
    return None, err


norm = lambda s: re.sub(r"[^\w]+", " ", html.unescape(re.sub(r"<[^>]+>", "", s or ""))).lower().strip()


def compare(e, rec):
    raw = norm(e["raw"].translate(DIG))
    t = rec.get("title") or ""
    t = norm(t[0] if isinstance(t, list) and t else t if isinstance(t, str) else "")
    if not t:
        sim = 0
    elif e["title"]:
        sim = difflib.SequenceMatcher(None, norm(e["title"]), t).ratio()
    elif t in raw:
        sim = 1
    else:
        w = t.split()
        sim = sum(x in raw.split() for x in w) / len(w)
    au = rec.get("author") or []
    fam = norm(au[0].get("family") or au[0].get("name") or au[0].get("literal") or "") if au else ""
    yrs = set()
    for k in ("issued", "published-print", "published-online", "published", "created"):
        d = (rec.get(k) or {}).get("date-parts") or [[None]]
        if d and d[0] and d[0][0] and k != "created":
            yrs.add(int(d[0][0]))
    body = DOI.sub(" ", e["raw"].translate(DIG))
    given = [int(e["year"])] if e["year"].isdigit() else [int(y) for y in re.findall(r"\b((?:19|20)\d\d)\b", body)]
    bad = []
    if sim < 0.8:
        bad.append("title differs: “%s”" % t[:90])
    if fam and fam not in raw:
        bad.append("first author is %s" % fam)
    if yrs and given and not yrs & set(given):
        bad.append("year is %s" % "/".join(map(str, sorted(yrs))))
    return sim, bad, fam, yrs


def check(e):
    doi = re.sub(r"^https?://(dx\.)?doi\.org/", "", e["doi"]).rstrip(".,;)]")
    if doi:
        j, err = get("https://api.crossref.org/works/" + urllib.parse.quote(doi))
        rec = j["message"] if j else None
        if not rec and err == "404":                      # DataCite, mEDRA and others
            rec, err = get("https://doi.org/" + urllib.parse.quote(doi), "application/vnd.citationstyles.csl+json")
            if not rec and err == "404":
                return "NOT FOUND", doi, "this DOI does not exist"
        if not rec:
            return "UNCHECKED", doi, "service error %s, run again" % err
        sim, bad, fam, yrs = compare(e, rec)
        t = " ".join(rec["title"]) if isinstance(rec.get("title"), list) else str(rec.get("title"))
        upd = [u.get("type", "") for u in rec.get("updated-by", [])]
        if any("retract" in u or "withdraw" in u for u in upd) or re.match(r"\W*(retracted|withdrawn)", t, re.I):
            return "RETRACTED", doi, "retracted: do not cite as evidence"
        if bad:
            return ("WRONG DOI" if sim < 0.5 else "MISMATCH"), doi, "; ".join(bad)
        return "OK", doi, ("note: " + ", ".join(upd)) if upd else ""
    j, err = get("https://api.crossref.org/works?rows=3&query.bibliographic=" + urllib.parse.quote(e["raw"][:300]))
    if not j:
        return "UNCHECKED", "", "service error %s, run again" % err
    for rec in j["message"]["items"]:
        sim, bad, _, _ = compare(e, rec)
        if sim >= 0.9 and not bad:
            return "ADD DOI", rec["DOI"], "record found; add this DOI"
    return "BY HAND", "", "no DOI and no match in Crossref (normal for books, Persian journals, reports): open the publisher, ISBN or SID/Magiran page and record the link"


def intext(path, refs):
    fs = [path] if os.path.isfile(path) else sorted(glob.glob(os.path.join(path, "**", "*.md"), recursive=True))
    t = "\n".join(read(f) for f in fs).translate(DIG)
    out, nums = [], set()
    for g in re.findall(r"\[(\d+(?:\s*[-–,،]\s*\d+)*)\](?!\()", t):
        for part in re.split(r"[,،]", g):
            a = [int(x) for x in re.findall(r"\d+", part)]
            nums.update(range(a[0], a[-1] + 1) if len(a) == 2 and a[1] - a[0] < 60 else a)
    if nums:
        miss = sorted(n for n in nums if n > len(refs) or n < 1)
        unused = [i + 1 for i in range(len(refs)) if i + 1 not in nums]
        out += ["- cited numbers without a reference: %s" % (miss or "none"), "- references never cited: %s" % (unused or "none")]
    else:
        c = set(re.findall(r"([^\W\d_][\w'’-]+)(?:\s+(?:et al\.?|and|&|و)\s*[^\W\d_]*\w*)?,?،?\s*\(?((?:1[3-9]|20)\d\d)[a-z]?\)?", t))
        raws = [norm(r["raw"].translate(DIG)) for r in refs]
        miss = sorted("%s %s" % x for x in c if x[0][0].isupper() and not any(norm(x[0]) in r and x[1] in r for r in raws))
        out += ["- author-year citations without a matching reference (check by eye): %s" % (", ".join(miss) or "none")]
    return out


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--refs", required=True); a.add_argument("--text"); a.add_argument("--report")
    a = a.parse_args()
    E = entries(a.refs)
    if not E:
        sys.exit("no references recognised in " + a.refs)
    rows, n = [], {}
    for i, e in enumerate(E, 1):
        s, d, note = check(e)
        n[s] = n.get(s, 0) + 1
        rows.append("| %d | %s | %s | %s | %s |" % (i, s, e["raw"][:80].replace("|", "/"), d, note.replace("|", "/")))
        time.sleep(0.3)
    out = ["# Reference check", "", "%d references: %s" % (len(E), ", ".join("%s %d" % x for x in sorted(n.items()))), "",
           "| # | Status | Reference | DOI | Note |", "|---|---|---|---|---|"] + rows
    if a.text:
        out += ["", "## In-text citations"] + intext(a.text, E)
    s = "\n".join(out) + "\n"
    if a.report:
        open(a.report, "w", encoding="utf-8").write(s)
    print(s)
    sys.exit(1 if set(n) & {"NOT FOUND", "WRONG DOI", "RETRACTED", "MISMATCH"} else 0)
