"""Find justified Persian lines that were torn apart (wide gaps between the words) in the PDF of the book.

  python check_gaps.py --chapters book/chapters --pdf book/Title.pdf --ragged book/ragged.txt

Writes the paragraphs to ragged.txt; then build again with book_docx.py --ragged book/ragged.txt: only those
paragraphs become right-aligned, all others stay justified. Needs pymupdf.
"""
import argparse, re, sys, unicodedata
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from book_docx import key

norm = lambda t: re.sub(r"[\W_]", "", unicodedata.normalize("NFKC", t).replace("ي", "ی").replace("ك", "ک")).lower()


def torn(pdf, limit):
    import pymupdf
    for n, page in enumerate(pymupdf.open(pdf), 1):
        rows = []
        for w in sorted(page.get_text("words"), key=lambda w: w[1] + w[3]):
            c = (w[1] + w[3]) / 2
            if rows and abs(rows[-1][0] - c) < 6: rows[-1][1].append(w)
            else: rows.append([c, [w]])
        for _, ws in rows:
            ws.sort(key=lambda w: w[0]); t = " ".join(w[4] for w in ws)
            if len(ws) < 3 or "...." in t or not re.search("[\u0600-\u06ff]", t) or ws[-1][2] - ws[0][0] < page.rect.width * .6: continue
            g = sorted(b[0] - a[2] for a, b in zip(ws, ws[1:]) if b[0] - a[2] > 1)
            if g and g[len(g) // 2] > limit: yield n, g[len(g) // 2], [norm(w[4]) for w in ws]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--chapters", required=True); a.add_argument("--pdf", required=True); a.add_argument("--ragged", required=True)
    a.add_argument("--limit", type=float, default=6.5, help="median gap in points; a normal space is about 3")
    o = a.parse_args(); paras = []
    for f in sorted(Path(o.chapters).glob("*.md")):
        for block in re.split(r"\n\s*\n|\n(?=>)", f.read_text(encoding="utf-8-sig")):
            t = re.sub(r"[*`]", "", " ".join(q.strip().lstrip("> ") for q in block.splitlines())).strip()
            if t: paras.append((norm(t), t))
    out = Path(o.ragged); old = out.read_text(encoding="utf-8").splitlines() if out.exists() else []
    have, new, lost = {q.split("|")[0] for q in old}, {}, []
    for page, gap, ws in torn(o.pdf, o.limit):
        ws = [w for w in ws if len(w) > 1]; size = sum(map(len, ws)) or 1
        score, t = max(((sum(len(w) for w in ws if w in s) / size, t) for s, t in paras), default=(0, ""))
        if score > .8: new[key(t)] = t
        else: lost.append(page)
        print(f"page {page}: gap {gap:.1f} pt  {t[:60] if score > .8 else '(paragraph not found: look at the page)'}")
    add = [f"{k}|{t[:50]}" for k, t in new.items() if k not in have]
    if add: out.write_text("\n".join(old + add) + "\n", encoding="utf-8")
    print(f"{len(new)} paragraph(s), {len(add)} new in {out}; {len(lost)} line(s) without a match")


if __name__ == "__main__":
    main()
