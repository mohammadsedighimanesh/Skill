# Convert the studio's Persian Markdown files to right-to-left Word files placed next to them.
# Usage: python md2docx.py <folder-or-file> [...]
#   every *.md under the folder gets a same-named .docx beside it (12_ARCHIVE is skipped).
# Prompts (```text blocks) become a boxed left-to-right block that is easy to select and copy.
import sys, os, re
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

NAVY = RGBColor(0x13, 0x18, 0x3D)
GOLD = RGBColor(0xB9, 0x8A, 0x2E)
FA_FONT = "Tahoma"
EN_FONT = "Calibri"
CODE_FONT = "Consolas"
PERSIAN = re.compile(r"[؀-ۿ‌‏ﭐ-﷿ﹰ-﻿«»؛،؟]")
SEG = re.compile(r"([؀-ۿ‌‏ﭐ-﷿ﹰ-﻿«»؛،؟]+(?:[  ]+[؀-ۿ‌‏ﭐ-﷿ﹰ-﻿«»؛،؟]+)*)")


LAT = re.compile(r"([A-Za-z0-9][A-Za-z0-9 _.\-/:+%#=,'\"&()\[\]]*[A-Za-z0-9)\]]|[A-Za-z0-9])")


def _is_lat(s):
    return bool(LAT.fullmatch(s)) and s.count("(") == s.count(")") and s.count("[") == s.count("]")


def lat_split(text):
    """Split into Latin runs and the rest; a Latin run never carries an unmatched bracket."""
    out, pos = [], 0
    for m in LAT.finditer(text):
        a, b = m.span()
        seg = text[a:b]
        while seg and (seg.count("(") != seg.count(")") or seg.count("[") != seg.count("]")):
            if seg[-1] in ")]":
                seg = seg[:-1]
            elif seg[0] in "([":
                seg = seg[1:]; a += 1
            else:
                k = max(seg.rfind("("), seg.rfind("["))
                seg = seg[:k].rstrip()
            b = a + len(seg)
        if not seg or not re.match(r"[A-Za-z0-9]", seg):
            continue
        out.append(text[pos:a]); out.append(seg); pos = b
    out.append(text[pos:])
    return out


def _is_rtl(p):
    pPr = p._p.pPr
    return pPr is not None and pPr.find(qn("w:bidi")) is not None


def set_rtl_par(p, rtl=True):
    pPr = p._p.get_or_add_pPr()
    for el in pPr.findall(qn("w:bidi")):
        pPr.remove(el)
    if rtl:
        b = OxmlElement("w:bidi")
        pPr.insert(0, b)
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    else:
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT


def font_run(r, fa, size=None, bold=None, color=None, font=None, italic=None):
    rPr = r._r.get_or_add_rPr()
    f = font or (FA_FONT if fa else EN_FONT)
    r.font.name = f
    rf = rPr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts"); rPr.insert(0, rf)
    for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rf.set(qn(a), f)
    if fa:
        rtl = OxmlElement("w:rtl"); rPr.append(rtl)
    if size:
        r.font.size = Pt(size)
        szcs = OxmlElement("w:szCs"); szcs.set(qn("w:val"), str(int(size * 2))); rPr.append(szcs)
    if bold:
        r.font.bold = True
        bcs = OxmlElement("w:bCs"); rPr.append(bcs)
    if italic:
        r.font.italic = True
    if color is not None:
        r.font.color.rgb = color


def add_text(p, text, size=10.5, bold=False, color=None, italic=False):
    """Inline markdown: **bold**, `code`, [text](url). Splits Persian and Latin into separate runs."""
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1", text)
    tokens = re.split(r"(\*\*[^*]+\*\*|`[^`]+`)", text)
    for tok in tokens:
        if not tok:
            continue
        b, code = bold, False
        if tok.startswith("**") and tok.endswith("**") and len(tok) > 4:
            tok, b = tok[2:-2], True
        elif tok.startswith("`") and tok.endswith("`") and len(tok) > 2:
            tok, code = tok[1:-1], True
        rtl_par = _is_rtl(p)
        parts = lat_split(tok) if rtl_par else [tok]
        for k, part in enumerate(parts):
            if not part:
                continue
            # in a right-to-left paragraph: Latin words are LTR runs, everything else (Persian,
            # spaces, punctuation) stays in RTL runs so Word does not move it to the wrong side
            fa = rtl_par and not _is_lat(part)
            r = p.add_run(part)
            font_run(r, fa, size=size - (0.5 if code and not fa else 0), bold=b, color=color,
                     font=(CODE_FONT if code and not fa else None), italic=italic)


def shade(cell_or_par_pr, fill):
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), fill)
    cell_or_par_pr.append(shd)


def borders(tbl, color="C9B98A", sz="6"):
    tblPr = tbl._tbl.tblPr
    b = OxmlElement("w:tblBorders")
    for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{side}")
        e.set(qn("w:val"), "single"); e.set(qn("w:sz"), sz); e.set(qn("w:space"), "0"); e.set(qn("w:color"), color)
        b.append(e)
    tblPr.append(b)


def rtl_table(tbl):
    tblPr = tbl._tbl.tblPr
    bv = OxmlElement("w:bidiVisual")
    tblPr.append(bv)


def para(doc_or_cell, rtl=True, space_after=4):
    p = doc_or_cell.add_paragraph()
    set_rtl_par(p, rtl)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(0)
    return p


def add_table(doc, rows):
    ncol = max(len(r) for r in rows)
    tbl = doc.add_table(rows=len(rows), cols=ncol)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    rtl_table(tbl); borders(tbl)
    for i, row in enumerate(rows):
        for j in range(ncol):
            cell = tbl.cell(i, j)
            txt = row[j] if j < len(row) else ""
            p = cell.paragraphs[0]
            set_rtl_par(p, bool(PERSIAN.search(txt)) or i == 0)
            p.paragraph_format.space_after = Pt(1)
            if i == 0:
                shade(cell._tc.get_or_add_tcPr(), "13183D")
                add_text(p, txt, size=9.5, bold=True, color=RGBColor(0xFF, 0xFF, 0xFF))
            else:
                if j == 0:
                    shade(cell._tc.get_or_add_tcPr(), "FBF0D4")
                add_text(p, txt, size=9.5)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def add_code(doc, lines):
    tbl = doc.add_table(rows=1, cols=1)
    borders(tbl, color="B98A2E", sz="8")
    cell = tbl.cell(0, 0)
    shade(cell._tc.get_or_add_tcPr(), "FFFDF6")
    first = True
    for ln in lines:
        p = cell.paragraphs[0] if first else cell.add_paragraph()
        first = False
        fa = bool(PERSIAN.search(ln))
        set_rtl_par(p, fa)
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(ln if ln else " ")
        font_run(r, fa, size=10, font=(None if fa else CODE_FONT))
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


USE_HEADING_STYLES = False


def add_toc(doc):
    p = para(doc, True)
    add_text(p, "فهرست", size=15, bold=True, color=NAVY)
    p = para(doc, True)
    r = p.add_run()
    for kind, text in (("begin", None), (None, r'TOC \o "1-2" \h \z \u'), ("separate", None), (None, None), ("end", None)):
        if kind:
            fc = OxmlElement("w:fldChar"); fc.set(qn("w:fldCharType"), kind); r._r.append(fc)
        elif text:
            it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = text; r._r.append(it)
        else:
            t = OxmlElement("w:t"); t.text = "فهرست را در Word با کلیک راست و Update Field به‌روز کنید."; r._r.append(t)
    doc.add_page_break()


def add_cover(doc, parts):
    for _ in range(7):
        para(doc, True)
    title, sub = parts[0], parts[1] if len(parts) > 1 else ""
    p = para(doc, True, space_after=10); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_text(p, title, size=28, bold=True, color=NAVY)
    if sub:
        p = para(doc, True, space_after=24); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        add_text(p, sub, size=16, bold=True, color=GOLD)
    for extra in parts[2:]:
        p = para(doc, True, space_after=6); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        add_text(p, extra, size=12, color=NAVY)
    doc.add_page_break()


def split_row(line):
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    cells, cur, in_code = [], "", False
    for ch in s:
        if ch == "`":
            in_code = not in_code
        if ch == "|" and not in_code:
            cells.append(cur.strip()); cur = ""
        else:
            cur += ch
    cells.append(cur.strip())
    return cells


def convert(md_path, docx_path=None):
    docx_path = docx_path or os.path.splitext(md_path)[0] + ".docx"
    with open(md_path, encoding="utf-8") as f:
        lines = f.read().splitlines()
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    sec.left_margin = sec.right_margin = Cm(2)
    sec.top_margin = sec.bottom_margin = Cm(1.8)
    sectPr = sec._sectPr
    bidi = OxmlElement("w:bidi"); sectPr.append(bidi)
    st = doc.styles["Normal"]
    st.font.name = FA_FONT; st.font.size = Pt(10.5)
    rpr = st.element.get_or_add_rPr()
    rf = rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts"); rpr.append(rf)
    for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rf.set(qn(a), FA_FONT)
    # footer: file name
    fp = sec.footer.paragraphs[0]; set_rtl_par(fp, True)
    add_text(fp, "سیناتک استودیو · " + os.path.splitext(os.path.basename(md_path))[0], size=8, color=GOLD)

    i, n = 0, len(lines)
    while i < n:
        ln = lines[i]
        s = ln.strip()
        if s == "[[PAGEBREAK]]":
            doc.add_page_break(); i += 1; continue
        if s == "[[TOC]]":
            add_toc(doc); i += 1; continue
        if s.startswith("[[COVER|"):
            add_cover(doc, s[8:-2].split("|")); i += 1; continue
        if s.startswith("```"):
            body = []; i += 1
            while i < n and not lines[i].strip().startswith("```"):
                body.append(lines[i]); i += 1
            i += 1
            add_code(doc, body); continue
        if s.startswith("|") and i + 1 < n and re.match(r"^\s*\|?\s*:?-{2,}", lines[i + 1]):
            rows = [split_row(ln)]; i += 2
            while i < n and lines[i].strip().startswith("|"):
                rows.append(split_row(lines[i])); i += 1
            add_table(doc, rows); continue
        m = re.match(r"^(#{1,4})\s+(.*)$", s)
        if m:
            lvl = len(m.group(1))
            p = para(doc, True, space_after=6)
            if USE_HEADING_STYLES and lvl <= 3:
                p.style = doc.styles[f"Heading {lvl}"]
                set_rtl_par(p, True)
            p.paragraph_format.space_before = Pt(10 if lvl > 1 else 0)
            p.paragraph_format.keep_with_next = True
            size = {1: 17, 2: 13.5, 3: 12, 4: 11}[lvl]
            add_text(p, m.group(2), size=size, bold=True, color=NAVY if lvl != 3 else GOLD)
            if lvl <= 2:
                pPr = p._p.get_or_add_pPr(); pb = OxmlElement("w:pBdr"); bt = OxmlElement("w:bottom")
                bt.set(qn("w:val"), "single"); bt.set(qn("w:sz"), "8" if lvl == 1 else "4"); bt.set(qn("w:space"), "2")
                bt.set(qn("w:color"), "B98A2E"); pb.append(bt); pPr.append(pb)
            i += 1; continue
        if not s:
            i += 1; continue
        if s in ("---", "***"):
            i += 1; continue
        if s.startswith(">"):
            p = para(doc, True)
            shade(p._p.get_or_add_pPr(), "FBF0D4")
            add_text(p, s.lstrip("> ").strip(), italic=False, color=NAVY)
            i += 1; continue
        m = re.match(r"^(\s*)([-*]|\d+[.)])\s+(.*)$", ln)
        if m:
            p = para(doc, bool(PERSIAN.search(m.group(3))) or not re.search(r"[A-Za-z]", m.group(3)), space_after=2)
            depth = len(m.group(1)) // 2
            p.paragraph_format.right_indent = Cm(0.6 + 0.6 * depth)
            mark = "•" if m.group(2) in "-*" else m.group(2)
            body = m.group(3)
            if body.startswith("[ ] "):
                mark, body = "☐", body[4:]
            add_text(p, mark + " " + body)
            i += 1; continue
        # plain paragraph: join soft-wrapped lines
        buf = [s]; i += 1
        while i < n and lines[i].strip() and not re.match(r"^(#|\||```|>|\s*[-*]\s|\s*\d+[.)]\s)", lines[i].strip()):
            buf.append(lines[i].strip()); i += 1
        txt = " ".join(buf)
        p = para(doc, bool(PERSIAN.search(txt)))
        add_text(p, txt)
    doc.save(docx_path)
    return docx_path


def walk(root):
    count = 0
    for dp, dn, fn in os.walk(root):
        dn[:] = [d for d in dn if d != "12_ARCHIVE"]
        for f in fn:
            if f.lower().endswith(".md"):
                convert(os.path.join(dp, f)); count += 1
    return count


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    total = 0
    for a in sys.argv[1:]:
        if os.path.isdir(a):
            total += walk(a)
        else:
            convert(a); total += 1
    print(f"converted {total} files")
