r"""Check that the passage behind every cited sentence really is in the source file.

  python check_evidence.py --evidence paper/evidence.csv --sources paper/sources --report paper/evidence_check.md

evidence.csv (UTF-8) columns: id, section, sentence, ref, source_file, page, passage, support
  sentence = the sentence in our text; passage = exact words copied from the source; support = full | partial
The script finds the passage in the source (.pdf .docx .txt .md), ignoring line breaks, hyphenation and letter case.
Whether the passage SUPPORTS the sentence is a reading judgement: the script only lists what to look at.
PDF needs PyMuPDF or pypdf. Scanned PDFs without text cannot be checked.
"""
import argparse, csv, html, os, re, sys, unicodedata, zipfile

T = str.maketrans({**dict(zip("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789")), "ي": "ی", "ك": "ک", "‌": "", "­": ""})


def norm(s):
    s = unicodedata.normalize("NFKC", s).translate(T)
    return re.sub(r"[\W_]+", "", s).lower()


def pages(p):
    e = os.path.splitext(p)[1].lower()
    if e == ".pdf":
        try:
            import pymupdf
            return [x.get_text() for x in pymupdf.open(p)]
        except ImportError:
            from pypdf import PdfReader
            return [x.extract_text() or "" for x in PdfReader(p).pages]
    if e == ".docx":
        x = zipfile.ZipFile(p).read("word/document.xml").decode("utf-8")
        return [html.unescape(re.sub(r"<[^>]+>", "", x.replace("</w:p>", "\n")))]
    return [open(p, encoding="utf-8-sig", errors="replace").read()]


def nums(s):
    return set(re.findall(r"\d+(?:[.,٫/]\d+)*", s.translate(T).replace("٫", ".")))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--evidence", required=True); a.add_argument("--sources", default="."); a.add_argument("--report")
    a = a.parse_args()
    cache, rows, cnt = {}, [], {}
    for r in csv.DictReader(open(a.evidence, encoding="utf-8-sig", newline="")):
        r = {k: (v or "").strip() for k, v in r.items() if k}
        p = os.path.join(a.sources, r.get("source_file", ""))
        q, note = norm(r.get("passage", "")), ""
        if not r.get("source_file") or not os.path.isfile(p):
            st, note = "NO SOURCE", "full text not in the sources folder"
        elif len(q) < 20:
            st, note = "NO PASSAGE", "copy the exact supporting words"
        else:
            if p not in cache:
                try:
                    cache[p] = [norm(x) for x in pages(p)]
                except Exception as e:
                    cache[p] = None; note = type(e).__name__
            ps = cache[p]
            if ps is None or not sum(map(len, ps)):
                st, note = "UNREADABLE", note or "no text layer: check by eye"
            else:
                hit = [i + 1 for i in range(len(ps)) if q in ps[i]] or [i + 1 for i in range(len(ps) - 1) if q in ps[i] + ps[i + 1]]
                if hit:
                    st = "FOUND"
                    if len(ps) > 1:
                        note = "PDF page %s" % ", ".join(map(str, hit[:3]))
                    miss = nums(re.sub(r"\[[\d,،\s–-]+\]|\([^()]*(?:1[3-9]|20)\d\d[a-z]?\)", "", r.get("sentence", "").translate(T))) - nums(r["passage"])
                    if miss:
                        st, note = "NUMBER?", note + "; number in our sentence but not in the passage: " + ", ".join(sorted(miss))
                    elif r.get("support", "").lower().startswith("part"):
                        st, note = "PARTIAL", note + "; narrow the sentence"
                else:
                    st, note = "NOT IN SOURCE", "the passage was not found: reread the source or drop the claim"
        cnt[st] = cnt.get(st, 0) + 1
        rows.append("| %s | %s | %s | %s | %s |" % (r.get("id", ""), st, r.get("ref", ""), r.get("sentence", "")[:90].replace("|", "/"), note.replace("|", "/")))
    s = "\n".join(["# Evidence check", "", "%d claims: %s" % (len(rows), ", ".join("%s %d" % x for x in sorted(cnt.items()))), "",
                   "| id | Status | Ref | Sentence | Note |", "|---|---|---|---|---|"] + rows) + "\n"
    if a.report:
        open(a.report, "w", encoding="utf-8").write(s)
    print(s)
    sys.exit(0 if set(cnt) <= {"FOUND"} else 1)
