"""Colour, icon and box design of the owner's books (the look itself; book_docx.py and make_box_template.py use it).

KIND holds every box: bar colour, body colour, Persian name, English name, what it is for. The first eleven are the
owner's own guide «راهنمای رنگ‌ها و کادرهای کتاب»; the others are additions for technical books.
Icons: assets/box-icons/<kind>.png (white line on the bar colour).
"""
import re
from pathlib import Path

from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_TABLE_ALIGNMENT as TA
from docx.enum.text import WD_ALIGN_PARAGRAPH as AL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Pt, RGBColor

ICONS = Path(__file__).resolve().parent.parent / "assets" / "box-icons"
KIND = {
    "learn":   ("1F4E79", "EAF2FA", "در این فصل می‌آموزید", "In this chapter", "هدف‌های فصل، در آغاز آن"),
    "def":     ("1D4FD8", "E8EFFD", "تعریف", "Definition", "معنای دقیق یک مفهوم اصلی"),
    "note":    ("8F5E0A", "FEF6DC", "نکته", "Note", "چیزی که برای فهم درست باید به یاد سپرد"),
    "formula": ("3B2FA0", "ECEBFA", "فرمول", "Formula", "رابطه، معنای هر نماد و واحد آن"),
    "example": ("2A7A50", "E8F5EE", "مثال فرضی", "Made-up example", "مثال با نام و عدد ساختگی"),
    "step":    ("1F6F8B", "EEF7FA", "حل گام‌به‌گام", "Step by step", "محاسبه با دست، از داده تا معنا"),
    "error":   ("C22F2F", "FCECEB", "خطای رایج", "Common mistake", "برداشت یا محاسبه نادرستی که زیاد دیده می‌شود"),
    "iran":    ("9A3412", "FCEFE6", "در ایران", "In Iran", "قانون، بازار یا رویه ایران، با تاریخ و منبع"),
    "world":   ("35506B", "EDF0F4", "از دنیای واقعی", "From the real world", "رویداد واقعی با منبع"),
    "desk":    ("6D3FB5", "F2ECFB", "روی میز مدیر", "On the manager's desk", "پرسش یا تصمیمی که به جلسه می‌برید"),
    "case":    ("0F6B66", "E3F3F1", "پرونده مشترک", "Running case", "گام تازه‌ای از نمونه‌ای که در همه فصل‌ها ادامه دارد"),
    # additions for technical books
    "map":     ("4A5568", "EEF0F3", "جایگاه فصل", "Where we are", "پیوند فصل با فصل‌های پیش و پس از آن"),
    "goal":    ("334E9E", "EAEEF9", "هدف و مسئله", "Goal and problem", "هدف کارگاه یا پروژه، سناریو و پرسش اصلی"),
    "tip":     ("0E7490", "E3F4F8", "نکته عملی", "Practical tip", "توصیه‌ای برای کار واقعی با ابزار"),
    "insight": ("4D6B1A", "F0F5E3", "خوانش نتیجه", "Reading the result", "معنای عددها و نمودارها به زبان ساده"),
    "warn":    ("B45309", "FEF1E0", "هشدار", "Warning", "کاری که به داده، هزینه یا امنیت آسیب می‌زند"),
    "check":   ("86308F", "F8EAF9", "بررسی سریع", "Quick check", "پرسش کوتاه میان فصل، همراه با پاسخ"),
    "code":    ("2F3E4E", "F3F5F7", "کد", "Code", "برنامه‌ای که می‌توانید اجرا کنید"),
    "output":  ("5B6B7C", "F8F9FA", "خروجی", "Output", "آنچه برنامه چاپ می‌کند"),
    "table":   ("1F4E79", "EEF4FA", "جدول", "Table", "مقایسه و دسته‌بندی"),
    "answer":  ("2A7A50", "EAF5EE", "پاسخ", "Answer", "پاسخ پرسش‌های پایان فصل"),
}
EN_USE = {
    "learn": "The aims of the chapter", "def": "The exact meaning of a main concept", "note": "What to remember to understand the rest", "formula": "The relation, its symbols and units",
    "example": "An example with invented names and numbers", "step": "A calculation by hand, from data to meaning", "error": "A wrong idea or calculation seen often", "iran": "Law, market or practice in Iran, with date and source",
    "world": "A real event with its source", "desk": "A question or decision for your next meeting", "case": "The next step of the case that runs through the book", "map": "How the chapter links to the others",
    "goal": "Aim, scenario and main question of a workshop", "tip": "Advice for real work with the tools", "insight": "What the numbers and charts mean", "warn": "What can harm data, cost or security",
    "check": "A short question with its answer", "code": "A program you can run", "output": "What the program prints", "table": "Comparison and grouping", "answer": "Answers to the questions of the chapter",
}
OWNER = list(KIND)[:11]
NEEDS_SOURCE = {"iran", "world"}
GUIDE_TITLE = {"fa": "راهنمای رنگ‌ها و کادرهای کتاب", "en": "Guide to the colours and boxes"}
GUIDE_TEXT = {"fa": "هر نوع مطلب در این کتاب رنگ، نشان و نام ثابت خود را دارد. با یک نگاه می‌فهمید تعریف می‌خوانید یا مثال، و وقتی دنبال فرمول یا هشدار برمی‌گردید زود پیدایش می‌کنید. در چاپ سیاه‌وسفید هم نشان و نام کافی است.",
              "en": "Every kind of material in this book has its own fixed colour, icon and name. The icon and the name are enough in a black-and-white print."}
LATIN, PERS = re.compile("[A-Za-z0-9_]"), re.compile("[\u0621-\u06cc]")
NAVY, SKY = "1D5273", "9DC3E6"


def x(s):
    return parse_xml(re.sub(r"^<([\w:]+)", lambda m: f"<{m[1]} {nsdecls('w')}", s, count=1))


def ragged(text):
    """True when justifying this Persian paragraph would tear the words apart: mostly Latin, or a long unbreakable Latin piece."""
    return len(LATIN.findall(text)) > len(PERS.findall(text)) or any(len(w) > 22 for w in re.findall(r"[A-Za-z0-9_./:\\=()\-]+", text))


def put(ppr, e):
    """replace one paragraph property and keep the order the schema wants"""
    order = ["pStyle", "keepNext", "keepLines", "pageBreakBefore", "widowControl", "numPr", "pBdr", "shd", "tabs", "bidi", "adjustRightInd", "snapToGrid",
             "spacing", "ind", "contextualSpacing", "mirrorIndents", "suppressOverlap", "jc", "textDirection", "textAlignment", "outlineLvl", "rPr", "sectPr"]
    name = lambda c: c.tag.split("}")[1]
    for o in ppr.findall(e.tag):
        ppr.remove(o)
    n = order.index(name(e))
    nxt = next((c for c in ppr if name(c) in order and order.index(name(c)) > n), None)
    nxt.addprevious(e) if nxt is not None else ppr.append(e)


def frame(color, v=1, h=4):
    return x("<w:pBdr>" + "".join(f'<w:{s} w:val="single" w:sz="4" w:space="{n}" w:color="{color}"/>' for s, n in (("top", v), ("left", h), ("bottom", v), ("right", h))) + "</w:pBdr>")


def shade(color):
    return x(f'<w:shd w:val="clear" w:color="auto" w:fill="{color}"/>')


class Boxes:
    """b is the Book of book_docx.py: it gives doc, fa, L (layout) and fill()."""

    def __init__(self, b):
        self.b, self.doc, self.used = b, b.doc, set()
        self.styles()

    # ---- styles: also usable by hand in Word ------------------------------------------------------------
    def styles(self):
        b, st = self.b, self.doc.styles
        body, size = b.L["body_font"], b.L["body_size"]

        def new(name, base="Normal", bold=False, color=None, pt=None, font=None):
            s = st.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
            s.base_style, s.quick_style = st[base], True
            b.style(name, font or body, pt or size, bold)
            if color:
                s.font.color.rgb = RGBColor.from_string(color)
            return s

        def space(s, before, after, line=1.0):
            f = s.paragraph_format
            f.space_before, f.space_after, f.line_spacing = Pt(before), Pt(after), line

        s = new("Box Bar", bold=True, color="FFFFFF"); space(s, 0, 0); s.paragraph_format.keep_with_next = True
        s = new("Box Text"); space(s, 1, 1, 1.05)
        s = new("Box Item", "Box Text"); space(s, 0.5, 0.5); s.paragraph_format.left_indent, s.paragraph_format.first_line_indent = Pt(13), Pt(-13)
        for name, kind, after in (("Code Bar", "code", 0), ("Output Bar", "output", 0), ("Table Bar", "table", 3)):
            s = new(name, bold=True, color="FFFFFF", pt=size - 1); space(s, 10, after, 1.05)
            f = s.paragraph_format; f.keep_with_next, f.left_indent, f.right_indent = True, Pt(5.6), Pt(5.6)
            p = s.element.get_or_add_pPr(); put(p, frame(KIND[kind][0])); put(p, shade(KIND[kind][0]))
        for name, kind in (("Code Block", "code"), ("Code Output", "output")):
            s = new(name, pt=max(8, size - 4.5)); space(s, 0, 0, 1.0)
            f = s.paragraph_format; f.left_indent, f.right_indent, f.alignment = Pt(5.6), Pt(5.6), AL.LEFT
            r = s.element.get_or_add_rPr().find(qn("w:rFonts"))
            for k in ("ascii", "hAnsi"):
                r.set(qn("w:" + k), "Consolas")
            p = s.element.get_or_add_pPr(); put(p, frame(KIND["code"][1])); put(p, shade(KIND[kind][1]))
        for i, (color, before, after) in enumerate(((None, 8, 13), (NAVY, 12, 5), ("1F6E9C", 8, 3)), 1):
            s = st[f"Heading {i}"]; space(s, before, after, 1.1); p = s.element.get_or_add_pPr()
            s.font.color.rgb = RGBColor.from_string(color or "FFFFFF")
            if i == 1:
                e = frame(NAVY, 8, 4); q = e.find(qn("w:bottom")); q.set(qn("w:sz"), "36"); q.set(qn("w:color"), SKY)
                put(p, e); put(p, shade(NAVY)); s.paragraph_format.alignment = AL.CENTER
                s.paragraph_format.left_indent = s.paragraph_format.right_indent = Pt(5)
            if i == 2:
                put(p, x(f'<w:pBdr><w:bottom w:val="single" w:sz="8" w:space="2" w:color="{SKY}"/></w:pBdr>'))

    # ---- pieces --------------------------------------------------------------------------------------------
    def name(self, kind):
        return KIND[kind][2 if self.b.fa else 3]

    def icon(self, p, kind, pt=13):
        r = p.add_run(); r.add_picture(str(ICONS / f"{kind}.png"), width=Pt(pt))
        pr = r._r.find(".//" + qn("wp:docPr")); pr.set("name", f"icon {kind}"); pr.set("descr", self.name(kind))
        r._r.get_or_add_rPr().append(x('<w:position w:val="-6"/>'))
        g = p.add_run("\u00a0 ")
        if self.b.fa:
            g.font.rtl = True

    def label(self, p, kind, text, pt=13):
        self.icon(p, kind, pt); self.b.fill(p, text, AL.LEFT, rtl=self.b.fa); self.used.add(kind)

    def gap(self, pt):
        p = self.doc.add_paragraph(); f = p.paragraph_format
        f.space_before = f.space_after = Pt(0); put(p._p.get_or_add_pPr(), x(f'<w:spacing w:before="0" w:after="0" w:line="{int(pt * 20)}" w:lineRule="exact"/>'))
        return p

    def grid(self, rows, widths):
        """borderless table over the full text width; widths in percent, so a box pasted in another page size still fits"""
        t = self.doc.add_table(rows, len(widths)); t.autofit = False; t.alignment = TA.CENTER; pr = t._tbl.tblPr
        if self.b.fa:
            pr.find(qn("w:tblStyle")).addnext(x("<w:bidiVisual/>")) if pr.find(qn("w:tblStyle")) is not None else pr.insert(0, x("<w:bidiVisual/>"))
        w = pr.find(qn("w:tblW")); w.set(qn("w:type"), "pct"); w.set(qn("w:w"), "5000")
        # no side margins on the table itself: with them Word makes a 100% table wider than the text
        m = x('<w:tblCellMar><w:left w:w="0" w:type="dxa"/><w:right w:w="0" w:type="dxa"/></w:tblCellMar>')
        look = pr.find(qn("w:tblLook")); look.addprevious(m) if look is not None else pr.append(m)
        total = int(self.b.width / 2.54 * 1440)
        for g, v in zip(t._tbl.tblGrid.findall(qn("w:gridCol")), widths):
            g.set(qn("w:w"), str(total * v // 100))
        for r in t.rows:
            r._tr.get_or_add_trPr().append(x("<w:cantSplit/>"))
            for c, v in zip(r.cells, widths):
                q = c._tc.get_or_add_tcPr().get_or_add_tcW(); q.set(qn("w:type"), "pct"); q.set(qn("w:w"), str(50 * v))
        return t

    def cell(self, c, color, top=40, bottom=40, side=140):
        pr = c._tc.get_or_add_tcPr(); pr.append(shade(color))
        pr.append(x(f'<w:tcMar><w:top w:w="{top}" w:type="dxa"/><w:left w:w="{side}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:right w:w="{side}" w:type="dxa"/></w:tcMar>'))
        pr.append(x('<w:vAlign w:val="center"/>'))
        return c.paragraphs[0]

    def text(self, p, s):
        """running text of a box: Persian justified, or right-aligned when it would be torn; Latin left-to-right"""
        rtl = bool(PERS.search(s)) or (self.b.fa and not re.search("[A-Za-z]", s))
        self.b.fill(p, s, AL.JUSTIFY if rtl and not self.b.is_ragged(s) else AL.LEFT, rtl)

    # ---- whole boxes -----------------------------------------------------------------------------------------
    def box(self, kind, lines, label=None):
        """bar with icon and name, light body under it; a line starting with - or 1. is an item"""
        self.gap(4).paragraph_format.keep_with_next = True
        t = self.grid(2, [100])
        p = self.cell(t.cell(0, 0), KIND[kind][0], 30, 30); p.style = "Box Bar"; self.label(p, kind, label or self.name(kind))
        c = t.cell(1, 0); p = self.cell(c, KIND[kind][1], 60, 80)
        if sum(map(len, lines)) > 900:                                        # a long box may run over the page
            tr = t.rows[1]._tr.trPr; tr.remove(tr.find(qn("w:cantSplit")))
        for i, s in enumerate(lines or [""]):
            q = p if i == 0 else c.add_paragraph()
            m = re.match(r"([-*]|[\d۰-۹]+[.)])\s+(.*)", s)
            q.style = "Box Item" if m else "Box Text"
            if m:
                self.b.fill(q, ("■ " if m[1] in "-*" else m[1] + " ") + m[2], AL.LEFT, rtl=bool(PERS.search(m[2])))
            else:
                self.text(q, s)
        self.gap(8)

    def formula(self, text=None, omml=None, lines=()):
        """formula left-to-right in the middle, Σ cell beside it; the meaning of the symbols under it"""
        self.gap(3).paragraph_format.keep_with_next = True
        t = self.grid(1, [8, 92]); p = self.cell(t.cell(0, 0), KIND["formula"][0], 40, 40, 0); p.style = "Box Bar"
        p.alignment = AL.CENTER; self.icon(p, "formula"); p._p.remove(p.runs[-1]._r); self.used.add("formula")
        c = t.cell(0, 1); p = self.cell(c, KIND["formula"][1], 60, 60); p.style = "Box Text"; p.alignment = AL.CENTER
        if omml is not None:
            p._p.append(omml)
        else:
            self.b.fill(p, text, AL.CENTER, rtl=False)
        for s in lines:
            q = c.add_paragraph(style="Box Text"); self.text(q, s)
        self.gap(7)

    def bar(self, kind, label):
        """caption bar above a listing, an output or a table"""
        p = self.doc.add_paragraph(style={"code": "Code Bar", "output": "Output Bar"}.get(kind, "Table Bar"))
        self.label(p, kind, label, 11)

    def listing(self, kind, lines, label=None):
        self.bar(kind, label or self.name(kind))
        for i, s in enumerate(lines):
            p = self.doc.add_paragraph(style="Code Block" if kind == "code" else "Code Output")
            p.add_run(s.replace("\t", "    ")); p.paragraph_format.keep_with_next = i < min(len(lines) - 1, 12)
        self.gap(7)

    def paint_table(self, t):
        """data table: head pale blue with dark text, rows in two shades"""
        t.alignment = TA.CENTER; pr = t._tbl.tblPr
        b = x("<w:tblBorders>" + "".join(f'<w:{s} w:val="single" w:sz="4" w:space="0" w:color="{c}"/>' for s, c in
              (("top", "1F4E79"), ("left", "C9D8E8"), ("bottom", "1F4E79"), ("right", "C9D8E8"), ("insideH", "C9D8E8"), ("insideV", "C9D8E8"))) + "</w:tblBorders>")
        nxt = next((c for c in pr if c.tag in [qn("w:" + n) for n in ("shd", "tblLayout", "tblCellMar", "tblLook")]), None)
        nxt.addprevious(b) if nxt is not None else pr.append(b)
        for i, r in enumerate(t.rows):
            r._tr.get_or_add_trPr().insert(0, x("<w:cantSplit/>"))
            for c in r.cells:
                c._tc.get_or_add_tcPr().append(shade("D6E4F2" if i == 0 else "F3F7FB" if i % 2 == 0 else "FFFFFF"))
                for run in c.paragraphs[0].runs if i == 0 else ():
                    run.font.color.rgb = RGBColor.from_string("1F4E79")
        self.used.add("table")

    def guide_rows(self, kinds):
        thin = len(kinds) > 14
        for k in kinds:
            t = self.grid(1, [34, 66]); a, d = t.rows[0].cells
            p = self.cell(a, KIND[k][0], *((12, 12) if thin else (35, 35))); p.style = "Box Bar"; self.label(p, k, self.name(k)); p.paragraph_format.keep_with_next = False
            p = self.cell(d, KIND[k][1], 15, 15); p.style = "Box Text"; self.b.fill(p, KIND[k][4] if self.b.fa else EN_USE[k], AL.LEFT, rtl=self.b.fa)
            self.gap(2.5 if thin else 4)

    def guide(self, kinds):
        """the page that tells the reader what the colours mean; only the boxes this book really has"""
        lang = "fa" if self.b.fa else "en"
        self.b.par(GUIDE_TITLE[lang], "Heading 1").paragraph_format.page_break_before = True
        self.b.par(GUIDE_TEXT[lang], None, AL.JUSTIFY).paragraph_format.space_after = Pt(6)
        self.guide_rows([k for k in KIND if k in kinds])
