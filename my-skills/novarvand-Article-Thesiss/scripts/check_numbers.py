r"""Compare the numbers (and wording) of a paper or book with the thesis it comes from.

  python check_numbers.py --source thesis.docx --target paper/sections [--report out.md]
  python check_numbers.py --residue --target paper/sections [--report out.md]

--source : one or more .docx / .md / .txt files (the thesis and, if any, raw result tables)
--target : files or folders with .docx / .md / .txt
Reads only; writes nothing except --report. Standard library only. Text inside pictures is not read.
Exit code 1 when something needs a look.
"""
import argparse
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
DIGITS = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩٫−–", "01234567890123456789.--")
PARTS = re.compile(r"word/(document|footnotes|endnotes)\.xml$")
RESIDUE = [
    r"پایان[\s‌]*نامه", r"رساله", r"استاد راهنما", r"استاد مشاور", r"این (پژوهش|تحقیق|مطالعه) در (پنج|شش) فصل",
    r"(در|به) فصل (بعد|قبل|حاضر|اول|دوم|سوم|چهارم|پنجم|ششم)", r"بیان مس[ئأ]له", r"ضرورت (و اهمیت )?(انجام )?(پژوهش|تحقیق)",
    r"پیشنهاد(ها|ات)ی? برای (پژوهش|تحقیقات)", r"\bthis (thesis|dissertation)\b", r"\bmy (thesis|dissertation)\b",
    r"\b(thesis|dissertation|supervisor|advisory committee)\b", r"\b(in|see) chapter (one|two|three|four|five|six|\d)\b",
]


def read(path):
    p = Path(path)
    if p.suffix.lower() == ".docx":
        out = []
        with zipfile.ZipFile(p) as z:
            for name in z.namelist():
                if PARTS.search(name):
                    root = ET.fromstring(z.read(name))
                    for par in root.iter(W + "p"):
                        out.append("".join((t.text or "") if t.tag == W + "t" else " "
                                           for t in par.iter() if t.tag in (W + "t", W + "tab", W + "br")))
        return out
    if p.suffix.lower() in (".md", ".txt", ".csv"):
        return p.read_text(encoding="utf-8-sig", errors="replace").splitlines()
    sys.exit(f"Unsupported file type: {p.name} (convert PDF to text or Word first)")


def files(paths):
    for x in paths:
        p = Path(x)
        if p.is_dir():
            yield from sorted(f for f in p.rglob("*") if f.suffix.lower() in (".docx", ".md", ".txt") and not f.name.startswith("~$"))
        elif p.exists():
            yield p
        else:
            sys.exit(f"Not found: {x}")


def numbers(line):
    s = line.translate(DIGITS)
    s = re.sub(r"https?://\S+|\b10\.\d{4,9}/\S+", " ", s)                      # links and DOIs
    s = re.sub(r"(?<=\d)[,٬،](?=\d{3}(?!\d))", "", s)                           # thousands separator
    s = re.sub(r"(?<=\d)/(?=\d+(?!\d*/))(?<![\d/]\d{4}/)", ".", s) if re.search("[\u0600-\u06ff]", s) else s  # Persian decimal slash
    for m in re.finditer(r"(?<![\w.])-?(?:\d+\.\d+|\d+|\.\d+)(?!\d|\.\d)", s):
        raw = m.group(0)
        yield raw, s[max(0, m.start() - 35): m.end() + 35].strip()


def norm(raw):
    x = raw.lstrip("-")
    x = "0" + x if x.startswith(".") else x
    return (x.rstrip("0").rstrip(".") if "." in x else x).lstrip("0") or "0"


def main():
    for st in (sys.stdout, sys.stderr):
        try:
            st.reconfigure(encoding="utf-8")
        except Exception:
            pass
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--source", nargs="+")
    a.add_argument("--target", nargs="+", required=True)
    a.add_argument("--residue", action="store_true", help="look for leftover thesis wording instead of numbers")
    a.add_argument("--report")
    o = a.parse_args()
    out, bad = [], 0

    if o.residue:
        out += ["# Thesis wording left in the text", "", "| File | Line | Found | Context |", "|---|---|---|---|"]
        for f in files(o.target):
            for i, ln in enumerate(read(f), 1):
                for pat in RESIDUE:
                    for m in re.finditer(pat, ln, re.I):
                        bad += 1
                        ctx = ln[max(0, m.start() - 30): m.end() + 30].replace("|", "/")
                        out.append(f"| {f.name} | {i} | {m.group(0)} | {ctx} |")
        out.append(f"\nFound: {bad}. Each one needs a look; some may be legitimate.")
    else:
        if not o.source:
            sys.exit("--source is required for the number check")
        known = {}
        for f in files(o.source):
            for ln in read(f):
                for raw, _ in numbers(ln):
                    known.setdefault(norm(raw), raw)
        if not known:
            sys.exit("No number could be read from the source. Is it scanned, or are its tables pictures?")
        dec = [k for k in known if "." in k]
        total = 0
        rows = []
        for f in files(o.target):
            for i, ln in enumerate(read(f), 1):
                for raw, ctx in numbers(ln):
                    n = norm(raw)
                    total += 1
                    if n in known:
                        continue
                    if n.isdigit() and int(n) <= 10:
                        continue                                                # list and section numbers
                    note = "not in source"
                    if "." in n:
                        d = len(n.split(".")[1])
                        near = [k for k in dec if len(k.split(".")[1]) > d and abs(float(k) - float(n)) <= 0.5 * 10 ** -d + 1e-12]
                        if near:
                            note = "rounded from " + ", ".join(sorted(near)[:3]) + "?"
                    elif re.fullmatch(r"(19|20|13|14)\d\d", n):
                        note = "year?"
                    bad += 1
                    rows.append(f"| {f.name} | {i} | {raw} | {note} | {ctx.replace('|', '/')} |")
        out += ["# Number check", "", f"Numbers in target: {total}. Not matched: {bad}. Distinct numbers in source: {len(known)}.",
                "A match means the value exists somewhere in the source, not that it is used in the right place. Signs are not compared. "
                "Whole numbers up to 10 are skipped.", "", "| File | Line | Number | Note | Context |", "|---|---|---|---|---|", *rows]

    text = "\n".join(out) + "\n"
    if o.report:
        Path(o.report).parent.mkdir(parents=True, exist_ok=True)
        Path(o.report).write_text(text, encoding="utf-8")
        print(f"{bad} item(s) to look at -> {o.report}")
    else:
        print(text)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
