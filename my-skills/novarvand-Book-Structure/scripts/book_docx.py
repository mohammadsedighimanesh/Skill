r"""Build one Word file of the book from the chapter files.

  python book_docx.py --chapters book/chapters --layout book/layout.json --out book/Title.docx

Chapters: .md files in name order. Understands # ## ### headings, paragraphs, - and 1. lists, tables,
> notes, **bold**, *italic*, `code`, ![caption](image path), $$ blocks (kept as text; set real equations in Word),
> [!kind] boxes and ``` listings of the owner's box design (references/box-design.md; "boxes": false turns it off).
Needs python-docx. Never overwrites an existing file.
"""
import argparse
import json
import re
import sys
from hashlib import md5
from pathlib import Path

try:
    from docx import Document
    from docx.enum.text import WD_ALIGN_PARAGRAPH as AL
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Cm, Pt, RGBColor
except ImportError:
    sys.exit("python-docx is missing: pip install python-docx")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import book_boxes as BB

BOX = re.compile(r">\s*\[!(\w+)\]\s*(.*)")
CAPTION = re.compile(r"(جدول|کد|برنامه|خروجی|Table|Listing|Output)\s*[\d۰-۹][\d۰-۹.\-–]*\s*[:.]")
key = lambda t: md5(re.sub(r"\W+", "", t).encode()).hexdigest()[:12]

TRIM = {"roqei": (14.5, 21.5), "vaziri": (16.5, 23.5), "rahli": (21, 28.5), "a4": (21, 29.7), "6x9": (15.24, 22.86), "7x10": (17.78, 25.4)}
FA = {"trim": "vaziri", "body_font": "B Nazanin", "latin_font": "Times New Roman", "heading_font": "B Titr", "body_size": 13.5, "h1": 20, "h2": 14, "h3": 13.5, "line_spacing": 1.2}
EN = {"trim": "6x9", "body_font": "Times New Roman", "latin_font": "Times New Roman", "heading_font": "Times New Roman", "body_size": 11, "h1": 20, "h2": 14, "h3": 12, "line_spacing": 1.15}
PERS = re.compile("[؀-ۿ]")
INLINE = re.compile(r"(`[^`]+`|\*\*.+?\*\*|(?<!\*)\*[^*\s][^*]*\*)")
PPR_AFTER_BIDI = [qn("w:" + t) for t in ("adjustRightInd", "snapToGrid", "spacing", "ind", "contextualSpacing", "mirrorIndents",
                                         "suppressOverlap", "jc", "textDirection", "textAlignment", "outlineLvl", "rPr", "sectPr")]


def el(tag, **kw):
    e = OxmlElement(tag)
    for k, v in kw.items():
        e.set(qn("w:" + k), str(v))
    return e


def cs_size(rpr, pt):
    old = rpr.find(qn("w:szCs"))
    if old is not None:
        rpr.remove(old)
    new, sz = el("w:szCs", val=int(pt * 2)), rpr.find(qn("w:sz"))
    sz.addnext(new) if sz is not None else rpr.append(new)


class Book:
    def __init__(self, conf):
        self.L, self.fa, self.doc = conf, conf["lang"] == "fa", Document()
        self.ragged, self.boxes = set(), None
        s = self.doc.sections[0]
        w, h = TRIM[conf["trim"]]
        m = {"inside": 2.2, "outside": 1.8, "top": 2.0, "bottom": 2.0, **conf.get("margins_cm", {})}
        s.page_width, s.page_height = Cm(w), Cm(h)
        s.left_margin, s.right_margin, s.top_margin, s.bottom_margin = Cm(m["inside"]), Cm(m["outside"]), Cm(m["top"]), Cm(m["bottom"])
        s.header_distance = s.footer_distance = Cm(1)
        self.width = w - m["inside"] - m["outside"]
        st = self.doc.settings.element
        zoom = st.find(qn("w:zoom"))
        mirror = el("w:mirrorMargins")
        zoom.addnext(mirror) if zoom is not None else st.insert(0, mirror)
        compat = st.find(qn("w:compat"))                      # current Word layout: a 100% table is as wide as the text
        for c in compat if compat is not None else ():
            if c.get(qn("w:name")) == "compatibilityMode":
                c.set(qn("w:val"), "15")
        if self.fa:
            grid = s._sectPr.find(qn("w:docGrid"))
            for e in (el("w:bidi"), el("w:rtlGutter")):
                grid.addprevious(e) if grid is not None else s._sectPr.append(e)
        self.style("Normal", conf["body_font"], conf["body_size"])
        self.doc.styles["Normal"].paragraph_format.line_spacing = conf["line_spacing"]
        for i, k in enumerate(("h1", "h2", "h3"), 1):
            self.style(f"Heading {i}", conf["heading_font"] if i < 3 else conf["body_font"], conf[k], True)
            f = self.doc.styles[f"Heading {i}"].paragraph_format
            f.keep_with_next, f.space_before, f.space_after = True, Pt((0, 14, 10)[i - 1]), Pt((24, 6, 4)[i - 1])
        self.style("Caption", conf["body_font"], max(9, conf["body_size"] - 2.5))
        p = s.footer.paragraphs[0]
        p.alignment = AL.CENTER
        self.field(p, "PAGE")
        if conf.get("boxes", True):
            self.boxes = BB.Boxes(self)

    def is_ragged(self, text):
        """right-aligned instead of justified: long Latin pieces, or found torn in the PDF by check_gaps.py"""
        return BB.ragged(text) or key(re.sub(r"[*`]", "", text)) in self.ragged

    def style(self, name, font, size, bold=False):
        st = self.doc.styles[name]
        st.font.size, st.font.bold, st.font.italic, st.font.color.rgb = Pt(size), bold, False, RGBColor(0, 0, 0)
        st.font.cs_bold = bold
        r = st.element.get_or_add_rPr()
        f = r.find(qn("w:rFonts"))
        if f is None:
            f = el("w:rFonts")
            r.insert(0, f)
        for k in list(f.attrib):
            del f.attrib[k]
        lat = self.L["latin_font"] if self.fa else font
        for k, v in (("ascii", lat), ("hAnsi", lat), ("eastAsia", lat), ("cs", font)):
            f.set(qn("w:" + k), v)
        cs_size(r, size)

    def field(self, p, code, text="1"):
        for kind in ("begin", "instr", "separate", "text", "end"):
            r = p.add_run()
            if kind == "instr":
                i = el("w:instrText")
                i.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
                i.text = f" {code} "
                r._r.append(i)
            elif kind == "text":
                r.text = text
            else:
                r._r.append(el("w:fldChar", fldCharType=kind))

    def par(self, text, style=None, align=None, rtl=None):
        return self.fill(self.doc.add_paragraph(style=style), text, align, rtl)

    def fill(self, p, text, align=None, rtl=None):
        if self.fa and self.L["body_font"].startswith("B "):
            text = text.replace("\u0647\u0654", "\u06c0")                   # B fonts have the joined form only
        if rtl is None:
            rtl = bool(PERS.search(text)) or (self.fa and not re.search("[A-Za-z]", text))
        if align is not None:
            p.alignment = align
        if rtl:
            ppr, b = p._p.get_or_add_pPr(), el("w:bidi")
            nxt = next((c for c in ppr if c.tag in PPR_AFTER_BIDI), None)
            nxt.addprevious(b) if nxt is not None else ppr.append(b)
        for part in INLINE.split(text):
            if not part:
                continue
            if part.startswith("`"):
                r = p.add_run(part.strip("`"))
                r.font.name = "Consolas"
                continue
            bold, ital = part.startswith("**"), part.startswith("*") and not part.startswith("**")
            t = part.strip("*") if bold or ital else part
            for c in (re.split(r"(https?://[^\s،؛]+[A-Za-z0-9/]|[A-Za-z][A-Za-z0-9 .,'&/+_-]*[A-Za-z0-9]|[A-Za-z])", t) if rtl else [t]):
                if not c:
                    continue
                r = p.add_run(c)
                r.bold, r.italic = bold or None, ital or None
                if bold:
                    r.font.cs_bold = True
                if rtl and not re.search("[A-Za-z]", c):
                    r.font.rtl = True
        return p

    def size(self, p, pt, bold=None):
        for r in p.runs:
            r.font.size = Pt(pt)
            cs_size(r._r.get_or_add_rPr(), pt)
            if bold:
                r.bold = r.font.cs_bold = True

    def table(self, rows):
        n = max(map(len, rows))
        t = self.doc.add_table(len(rows), n, style="Table Grid")
        if self.fa:
            t._tbl.tblPr.find(qn("w:tblStyle")).addnext(el("w:bidiVisual"))
        small = max(8.5, self.L["body_size"] - 2.5)
        for i, row in enumerate(rows):
            for j in range(n):
                p = self.fill(t.cell(i, j).paragraphs[0], row[j] if j < len(row) else "", AL.CENTER if i == 0 else None)
                p.paragraph_format.line_spacing = 1
                self.size(p, small, i == 0)
        if self.boxes:
            self.boxes.paint_table(t)
        t.rows[0]._tr.get_or_add_trPr().append(el("w:tblHeader"))
        self.doc.add_paragraph().paragraph_format.space_after = Pt(2)

    def front(self):
        for _ in range(6):
            self.doc.add_paragraph()
        if self.L.get("title"):
            self.size(self.par(self.L["title"], None, AL.CENTER), 26, True)
        if self.L.get("author"):
            self.par(self.L["author"], None, AL.CENTER)
        self.doc.add_page_break()
        contents = "فهرست مطالب" if self.fa else "Contents"
        if self.boxes:                                       # same banner as a chapter, but not an entry of the contents
            st = self.doc.styles.add_style("Contents Title", 1)
            st.base_style = self.doc.styles["Heading 1"]
            BB.put(st.element.get_or_add_pPr(), el("w:outlineLvl", val=9))
            self.par(contents, "Contents Title")
        else:
            self.size(self.par(contents, None, AL.CENTER), self.L["h2"], True)
        p = self.par("", rtl=self.fa)
        self.field(p, r'TOC \o "1-3" \h \z \u',
                   "راست‌کلیک و Update Field" if self.fa else "Right-click and choose Update Field")

    def chapter(self, path):
        self.caption = None
        lines, i, first, warn = path.read_text(encoding="utf-8-sig").splitlines(), 0, True, []
        if not any(x.startswith("# ") for x in lines):
            warn.append(f"{path.name}: no '# ' chapter title")
        while i < len(lines):
            s = lines[i].strip()
            i += 1
            if not s or s == "---":
                continue
            if s.startswith("```"):
                info, buf = s.strip("`").strip(), []
                while i < len(lines) and not lines[i].strip().startswith("```"):
                    buf.append(lines[i].rstrip())
                    i += 1
                i += 1
                kind = "output" if info.split(" ")[0].lower() in ("output", "text", "console") else "code"
                if self.boxes:
                    self.boxes.listing(kind, buf, self.caption)
                    self.caption = None
                else:
                    for q in buf:
                        self.par(q, None, AL.LEFT, rtl=False)
                first = True
                continue
            m = BOX.match(s)
            if m and self.boxes:
                kind, label, buf = m[1].lower(), m[2].strip(), []
                while i < len(lines) and lines[i].strip().startswith(">") and not BOX.match(lines[i].strip()):
                    t = lines[i].strip()[1:].strip()
                    i += 1
                    if t:
                        buf.append(t)
                if kind not in BB.KIND or kind in ("code", "output", "table"):
                    warn.append(f"{path.name}: unknown box [!{kind}], made a note")
                    kind = "note"
                if kind in BB.NEEDS_SOURCE and not re.search(r"منبع|Source|\[[\d۰-۹]+\]|\([^)]*[\d۰-۹]{4}[^)]*\)|\[\^", " ".join(buf)):
                    warn.append(f"{path.name}: box «{label or self.boxes.name(kind)}» has no source")
                if not buf:
                    warn.append(f"{path.name}: empty box [!{kind}]")
                if kind == "formula" and buf:
                    self.boxes.formula(buf[0].strip("$ "), lines=buf[1:])
                    warn.append(f"{path.name}: formula kept as text, set it in Word")
                else:
                    self.boxes.box(kind, buf, label)
                first = True
                continue
            m = re.match(r"(#{1,4})\s+(.*)", s)
            if m:
                p = self.par(m[2], f"Heading {min(3, len(m[1]))}")
                if len(m[1]) == 1:
                    p.paragraph_format.page_break_before = True
                first = True
                continue
            if s.startswith("|") and i < len(lines) and re.match(r"\s*\|?\s*:?-{2,}", lines[i]):
                rows = [[c.strip() for c in s.strip("|").split("|")]]
                i += 1
                while i < len(lines) and lines[i].strip().startswith("|"):
                    rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                    i += 1
                self.table(rows)
                first = True
                continue
            m = re.match(r"!\[(.*?)\]\((.+?)\)$", s)
            if m:
                img = (path.parent / m[2]).resolve()
                if img.exists():
                    self.doc.add_picture(str(img), width=Cm(self.width * 0.85))
                    self.doc.paragraphs[-1].alignment = AL.CENTER
                    self.doc.paragraphs[-1].paragraph_format.keep_with_next = True
                else:
                    warn.append(f"{path.name}: image not found {m[2]}")
                    self.par(f"[{m[2]}]", None, AL.CENTER)
                self.par(m[1], "Caption", AL.CENTER)
                continue
            if s.startswith("$$"):
                buf = [s]
                while not (len("".join(buf)) > 3 and buf[-1].endswith("$$")) and i < len(lines):
                    buf.append(lines[i].strip())
                    i += 1
                if self.boxes:
                    self.boxes.formula(" ".join(buf).strip("$ "))
                else:
                    self.par(" ".join(buf).strip("$ "), None, AL.CENTER, rtl=False)
                warn.append(f"{path.name}: formula kept as text, set it in Word")
                continue
            m = re.match(r"([-*]|\d+[.)])\s+(.*)", s)
            if m:
                f = self.par(("• " if m[1] in "-*" else m[1] + " ") + m[2]).paragraph_format
                f.left_indent, f.first_line_indent = Cm(0.9), Cm(-0.5)
                continue
            if s.startswith(">"):
                m = BOX.match(s)                              # box design off: the label stays as a bold line
                if m:
                    s = f"**{m[2].strip() or (BB.KIND[m[1]][2 if self.fa else 3] if m[1] in BB.KIND else '')}**"
                if self.boxes:
                    self.boxes.box("note", [s.lstrip("> ")])
                    continue
                f = self.par(s.lstrip("> ")).paragraph_format
                f.left_indent = f.right_indent = Cm(0.8)
                continue
            nxt = next((q.strip() for q in lines[i:] if q.strip()), "")
            m = CAPTION.match(s)
            if self.boxes and m and nxt.startswith("|") and m[1] in ("جدول", "Table"):
                self.boxes.bar("table", s.strip("*"))
                continue
            if self.boxes and m and nxt.startswith("```"):
                self.caption = s.strip("*")
                continue
            while i < len(lines) and lines[i].strip() and not re.match(r"\s*(#|\||>|```|!\[|\$\$|[-*]\s|\d+[.)]\s)", lines[i]):
                s += " " + lines[i].strip()
                i += 1
            rtl = bool(PERS.search(s)) or not self.fa
            f = self.par(s, None, AL.LEFT if self.boxes and (not rtl or self.fa and self.is_ragged(s)) else AL.JUSTIFY).paragraph_format
            f.space_after = Pt(3)
            if not first:
                f.first_line_indent = Cm(0.5)
            first = False
        return warn


def main():
    for st in (sys.stdout, sys.stderr):
        try:
            st.reconfigure(encoding="utf-8")
        except Exception:
            pass
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--chapters", required=True)
    a.add_argument("--layout")
    a.add_argument("--out", required=True)
    a.add_argument("--ragged", help="list written by check_gaps.py: paragraphs to right-align")
    o = a.parse_args()
    out = Path(o.out)
    if out.exists():
        sys.exit(f"Already exists, nothing was changed: {out}")
    user = json.loads(Path(o.layout).read_text(encoding="utf-8-sig")) if o.layout else {}
    lang = user.get("lang") or "fa"
    conf = {**(FA if lang == "fa" else EN), **{k: v for k, v in user.items() if v not in ("", None)}, "lang": lang}
    if conf["trim"] not in TRIM:
        sys.exit("trim must be one of: " + ", ".join(TRIM))
    ch = sorted(Path(o.chapters).glob("*.md"))
    if not ch:
        sys.exit("No .md chapter found")
    b = Book(conf)
    if o.ragged and Path(o.ragged).exists():
        b.ragged = {q.split("|")[0] for q in Path(o.ragged).read_text(encoding="utf-8").splitlines() if q}
    b.front()
    mark = b.doc.element.body[-1]                              # the section properties: chapters go before it
    here = mark.getprevious()
    warn = [w for c in ch for w in b.chapter(c)]
    if b.boxes and conf.get("guide", True) and b.boxes.used:   # the guide lists only the boxes that were really used
        last = mark.getprevious()
        b.boxes.guide(b.boxes.used)
        page, e = [], last.getnext()
        while e is not mark:
            page.append(e)
            e = e.getnext()
        for e in reversed(page):
            here.addnext(e)
        first = page[-1].getnext()
        if first is not None and first is not mark:
            first.get_or_add_pPr().get_or_add_pageBreakBefore()
    out.parent.mkdir(parents=True, exist_ok=True)
    b.doc.save(out)
    print(f"{len(ch)} chapter(s), trim {conf['trim']} -> {out}")
    for w in dict.fromkeys(warn):
        print("CHECK:", w)


if __name__ == "__main__":
    main()
