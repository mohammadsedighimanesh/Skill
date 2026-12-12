# -*- coding: utf-8 -*-
"""Generate the Persian Word documents from registry.json.

  python catalogue.py      writes 1_Guides\\۱_راهنمای_شروع_و_استفاده.docx and 1_Guides\\۲_فهرست_کامل_اسکیل‌ها.docx

Run it after build.py whenever skills or domains change.
"""
import json, os, re, datetime
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

SYS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(SYS)
REG = os.path.join(SYS, "registry.json")
GUIDES = os.path.join(ROOT, "1_Guides")
HOME = os.path.expanduser("~")
FA_FONT, LAT_FONT, MONO = "Tahoma", "Calibri", "Consolas"
LATIN = re.compile(r"([A-Za-z0-9][A-Za-z0-9_\-:./\\@$%+#=<>()\[\]'\"`*&|~ ,]*[A-Za-z0-9)\]>'\"`]|[A-Za-z0-9])")
HAS_FA = re.compile(r"[\u0600-\u06FF]")
DOMAIN_FA = {"general": "عمومی", "mindrally-cursor-rules": "قواعد برنامه‌نویسی mindrally", "open-design-templates": "قالب‌های Open Design",
             "composio-codex": "مجموعهٔ Composio", "codex-duplicates": "تکراری‌های کدکس"}


# ---------------------------------------------------------------- low-level RTL helpers
def _bidi(p, on=True):
    pPr = p._p.get_or_add_pPr()
    b = pPr.find(qn("w:bidi"))
    if on and b is None:
        b = OxmlElement("w:bidi")
        pPr.insert(0, b)
    if not on and b is not None:
        pPr.remove(b)


def _run(p, text, size=10.5, bold=False, color=None, mono=False, rtl=True):
    r = p.add_run(text)
    font = MONO if mono else (FA_FONT if rtl else LAT_FONT)
    r.font.name = font
    rpr = r._r.get_or_add_rPr()
    fonts = rpr.get_or_add_rFonts()
    for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        fonts.set(qn(a), font if a != "w:cs" else (FA_FONT if not mono else MONO))
    r.font.size = Pt(size)
    cs = OxmlElement("w:szCs")
    cs.set(qn("w:val"), str(int(size * 2)))
    rpr.append(cs)
    r.bold = bold
    r.font.cs_bold = bold
    r.font.rtl = rtl
    if color:
        r.font.color.rgb = RGBColor.from_string(color)
    return r


def text(p, s, size=10.5, bold=False, color=None):
    """Write mixed Persian/Latin text: Persian runs are RTL, Latin tokens LTR."""
    if not HAS_FA.search(s):
        _bidi(p, False)
        _run(p, s, size, bold, color, rtl=False)
        return p
    _bidi(p, True)
    pos = 0
    for m in LATIN.finditer(s):
        if m.start() > pos:
            _run(p, s[pos:m.start()], size, bold, color)
        _run(p, m.group(0), size, bold, color, rtl=False)
        pos = m.end()
    if pos < len(s):
        _run(p, s[pos:], size, bold, color)
    return p


class Doc:
    def __init__(self, title, subtitle):
        self.d = Document()
        sec = self.d.sections[0]
        sec.left_margin = sec.right_margin = Cm(1.8)
        sec.top_margin = sec.bottom_margin = Cm(1.6)
        st = self.d.styles["Normal"]
        st.font.name = FA_FONT
        st.font.size = Pt(10.5)
        self.para(title, 20, True, "1F3864")
        self.para(subtitle, 10, color="595959")

    def para(self, s, size=10.5, bold=False, color=None, space=4):
        p = self.d.add_paragraph()
        p.paragraph_format.space_after = Pt(space)
        return text(p, s, size, bold, color)

    def h1(self, s):
        p = self.para(s, 15, True, "1F3864", 6)
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.keep_with_next = True
        return p

    def h2(self, s):
        p = self.para(s, 12.5, True, "2E75B6", 4)
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.keep_with_next = True
        return p

    def bullet(self, s):
        return self.para("• " + s)

    def code(self, s):
        """Commands, paths, examples typed by the user: own LTR line, monospace."""
        p = self.d.add_paragraph()
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.left_indent = Cm(0.6)
        if HAS_FA.search(s):
            text(p, s, 10, False, "C00000")
        else:
            _bidi(p, False)
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            _run(p, s, 9.5, False, "C00000", mono=True, rtl=False)
        return p

    def table(self, header, rows, widths=None):
        t = self.d.add_table(rows=1, cols=len(header))
        t.style = "Table Grid"
        tblPr = t._tbl.tblPr
        bv = OxmlElement("w:bidiVisual")
        tblPr.append(bv)
        for i, h in enumerate(header):
            c = t.rows[0].cells[i]
            c.paragraphs[0].text = ""
            text(c.paragraphs[0], h, 10, True, "FFFFFF")
            shd = OxmlElement("w:shd")
            shd.set(qn("w:fill"), "2E75B6")
            shd.set(qn("w:val"), "clear")
            c._tc.get_or_add_tcPr().append(shd)
        for row in rows:
            cells = t.add_row().cells
            for i, v in enumerate(row):
                text(cells[i].paragraphs[0], str(v), 9)
        if widths:
            for row in t.rows:
                for i, w in enumerate(widths):
                    row.cells[i].width = Cm(w)
        self.d.add_paragraph()
        return t

    def save(self, path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        self.d.save(path)
        # a copy travels with the package (GitHub)
        docs = os.path.join(SYS, "docs")
        os.makedirs(docs, exist_ok=True)
        self.d.save(os.path.join(docs, os.path.basename(path)))
        print("wrote", path)


# ---------------------------------------------------------------- documents
def load():
    return json.load(open(REG, encoding="utf-8"))


def catalogue(reg):
    today = datetime.date.today().isoformat()
    skills = reg["skills"]
    doms = reg["domains"]
    dtitle = {d["id"]: d["title"] for d in doms}
    D = Doc("فهرست کامل اسکیل‌ها بر اساس دسته", f"ساخته‌شده خودکار از registry.json — {today}")
    D.h1("خلاصه")
    counts = []
    for d in doms:
        n = sum(1 for s in skills.values() if s["domain"] == d["id"])
        counts.append([d["title"], d["hub"], str(n), str(len(d["stages"]))])
    counts.append(["عمومی (بدون هماهنگ‌کننده)", "—", str(sum(1 for s in skills.values() if s["domain"] == "general")), "—"])
    D.table(["دسته", "هماهنگ‌کننده", "تعداد اسکیل", "تعداد مرحله"], counts, [6, 4, 3, 3])
    D.para(f"اسکیل‌های فعال: {sum(1 for s in skills.values() if not s.get('plugin'))} عدد، به‌اضافهٔ {sum(1 for s in skills.values() if s.get('plugin'))} اسکیل از پلاگین‌ها که در مرحله‌ها استفاده شده‌اند. "
           f"اسکیل‌های بایگانی‌شده: {len(reg.get('archived', {}))} عدد (در " + os.path.join(ROOT, "5_Archive") + "، قابل بازگردانی).")

    for d in doms + [{"id": "general", "hub": None, "title": "اسکیل‌های عمومی", "stages": []}]:
        D.h1(d["title"] + (f" — /{d['hub']}" if d.get("hub") else ""))
        if d.get("hub"):
            D.para("واژه‌های فعال‌کننده: " + "، ".join(d["triggers_fa"]))
            D.para("English triggers: " + ", ".join(d["triggers_en"]))
            D.h2("مرحله‌های کار")
            D.table(["#", "مرحله", "اسکیل‌ها (اولی پیش‌فرض)", "خروجی"],
                    [[str(i), st["title"], ", ".join(st["skills"]) + (f" — {st['note']}" if st.get("note") else ""), st.get("output", "")]
                     for i, st in enumerate(d["stages"], 1)], [1, 4.5, 8, 3.5])
            D.h2("همهٔ اسکیل‌های این دسته")
        rows = [[n, s.get("fa", ""), "پلاگین" if s.get("plugin") else s.get("source", "")]
                for n, s in sorted(skills.items()) if s["domain"] == d["id"]]
        D.table(["نام اسکیل", "کاربرد", "منبع"], rows, [5, 8, 4])

    D.h1("اسکیل‌های بایگانی‌شده")
    D.para("این اسکیل‌ها تکراری، ضعیف‌تر از جایگزین یا خارج از نیاز بودند. حذف نشده‌اند و هر کدام با یک پیام برمی‌گردد: «اسکیل X را از بایگانی برگردان».")
    groups = {}
    for n, s in reg.get("archived", {}).items():
        groups.setdefault(s.get("domain", "general"), []).append(n)
    for g, names in sorted(groups.items()):
        D.h2(f"{dtitle.get(g, DOMAIN_FA.get(g, g))} ({len(names)})")
        D.code(", ".join(sorted(names)))
    D.save(os.path.join(GUIDES, "۲_فهرست_کامل_اسکیل‌ها.docx"))


def guide(reg):
    today = datetime.date.today().isoformat()
    doms = reg["domains"]
    D = Doc("راهنمای شروع و استفاده از اسکیل‌ها", f"Claude Code و Codex — به‌روز شده {today}")

    D.h1("۱. خلاصه در یک نگاه")
    D.bullet("اسکیل‌ها در ۱۰ دسته مرتب شده‌اند. هر دسته یک «هماهنگ‌کننده» (hub) دارد که بقیهٔ اسکیل‌های آن دسته را مرحله به مرحله باز می‌کند.")
    D.bullet("لازم نیست اسم اسکیل‌ها را بدانید. کافی است کارتان را عادی بنویسید؛ Claude از روی واژه‌های کلیدی، هماهنگ‌کنندهٔ درست را خودش باز می‌کند.")
    D.bullet("اگر خواستید مطمئن شوید، اسم هماهنگ‌کننده را با / بنویسید، مثلاً /film-studio.")
    D.bullet("افزودن اسکیل یا دستهٔ جدید هم با یک پیام انجام می‌شود (بخش ۵).")

    D.h1("۲. دسته‌ها، هماهنگ‌کننده‌ها و واژه‌های فعال‌کننده")
    D.table(["دسته", "هماهنگ‌کننده", "چند واژهٔ فعال‌کننده"],
            [[d["title"], "/" + d["hub"], "، ".join(d["triggers_fa"][:7])] for d in doms], [5, 4, 8])

    D.h1("۳. فعال‌شدن خودکار چطور کار می‌کند")
    D.para("سه لایه با هم کار می‌کنند:")
    D.bullet("توضیحات هر هماهنگ‌کننده: در بالای هر hub فهرست واژه‌های فارسی و انگلیسی نوشته شده است. Claude همیشه این توضیحات را می‌بیند و وقتی درخواست شما به آن‌ها شبیه باشد، hub را باز می‌کند.")
    D.bullet("جدول مسیریابی: یک جدول در فایل سراسری CLAUDE.md (برای Claude) و AGENTS.md (برای Codex) گذاشته شده که در همهٔ پروژه‌ها خوانده می‌شود و می‌گوید «اول دسته را تشخیص بده، بعد hub آن را باز کن».")
    D.code("~\\.claude\\CLAUDE.md")
    D.code("~\\.codex\\AGENTS.md")
    D.bullet("کوچک نگه‌داشتن فهرست: اسکیل‌های تخصصی فقط با «نام» در فهرست Claude دیده می‌شوند (تنظیم skillOverrides در settings.json). این کار جلوی شلوغ شدن و نادیده‌گرفته‌شدن را می‌گیرد؛ hubها کامل دیده می‌شوند و خودشان اسکیل تخصصی مناسب را صدا می‌زنند.")
    D.code("~\\.claude\\settings.json  (skillOverrides)")
    D.para("هر hub این کارها را می‌کند: فقط سؤال‌های لازم را یک بار می‌پرسد، یک مرحله را انجام می‌دهد، در یک خط می‌گوید کدام اسکیل را باز کرده، خروجی را در پوشهٔ پروژه ذخیره می‌کند و برای مرحلهٔ بعد منتظر تأیید شما می‌ماند.")

    D.h1("۴. سه راه استفاده")
    D.table(["راه", "مثال", "چه وقت"], [
        ["خودکار", "می‌خواهم یک فیلم کوتاه ۱۰ دقیقه‌ای درام بنویسم", "بیشتر وقت‌ها؛ ساده‌ترین راه"],
        ["نام هماهنگ‌کننده", "/research-studio مرور ادبیات دربارهٔ اضطراب امتحان", "وقتی می‌خواهید حتماً همان دسته باز شود"],
        ["نام اسکیل تخصصی", "/dcf-model ارزش‌گذاری شرکت X", "وقتی دقیقاً می‌دانید کدام اسکیل را می‌خواهید"],
    ], [3.5, 8.5, 5])
    D.para("در Codex به‌جای / از $ استفاده کنید، مثلاً $film-studio. Codex هماهنگ‌کننده‌ها را از پوشهٔ خودش و اسکیل‌های تخصصی را از مسیر کامل پوشهٔ Claude می‌خواند. فعال‌شدن خودکار در Codex هنوز آزمایش نشده است؛ اگر خودکار باز نشد، نام hub را بنویسید.")

    D.h1("۵. مدیریت با پیام (skill-manager)")
    D.para("همهٔ کارهای مدیریتی را اسکیل skill-manager انجام می‌دهد. کافی است پیام بدهید:")
    D.table(["کار", "پیام نمونه"], [
        ["افزودن اسکیل به یک دسته", "این اسکیل را به دستهٔ فیلم اضافه کن: https://github.com/owner/repo"],
        ["افزودن یک مجموعه", "از این مخزن بهترین اسکیل‌های مالی را بررسی و اضافه کن: <لینک>"],
        ["دستهٔ جدید", "یک دستهٔ جدید برای «آموزش و تدریس» بساز و بهترین اسکیل‌هایش را پیدا کن"],
        ["حذف (بایگانی)", "اسکیل X را بایگانی کن"],
        ["بازگرداندن", "اسکیل X را از بایگانی برگردان به دستهٔ بک‌اند"],
        ["بررسی سلامت", "اسکیل‌ها را چک کن ببین مشکلی هست؟"],
        ["فهرست", "اسکیل‌های دستهٔ مالی را نشانم بده"],
    ], [5, 12])
    D.h2("ارزیابی پیش از افزودن")
    D.bullet("اسکیل دانلود می‌شود ولی هیچ اسکریپتی از آن اجرا نمی‌شود.")
    D.bullet("اسکن امنیتی: دنبال دستورهای خطرناک، ارسال اطلاعات به بیرون و جملات فریبنده می‌گردد.")
    D.bullet("مقایسه با اسکیل‌های موجود: اگر کار مشابهی را اسکیل دیگری بهتر انجام دهد، رد می‌شود و دلیلش گفته می‌شود. اگر بهتر باشد، جایگزین می‌شود و قبلی به بایگانی می‌رود.")
    D.bullet("اولویت: سازندهٔ رسمی > ستاره و فعالیت بیشتر > دستورالعمل روشن‌تر. هر مرحله حداکثر ۴ تا ۵ اسکیل دارد.")
    D.bullet("در پایان یک جدول کوتاه می‌گیرید: چه اضافه شد، چه رد شد و چرا، چه بایگانی شد.")

    D.h1("۶. ساختار پوشهٔ " + ROOT)
    D.table(["پوشه", "محتوا"], [
        ["0_System", "قلب سیستم: registry.json (تنها منبع حقیقت) و ابزارها در tools"],
        ["0_System\\incoming", "مخزن‌های دانلودشده برای بررسی"],
        ["1_Guides", "همین راهنما و فهرست کامل اسکیل‌ها (هر دو خودکار ساخته می‌شوند)"],
        ["2_Skill_Repos", "نسخه‌های مرجع مخزن‌های قبلی"],
        ["3_Film_Studio_Skill", "نسخهٔ قدیمی هماهنگ‌کنندهٔ فیلم (نسخهٔ فعال اکنون خودکار ساخته می‌شود)"],
        ["4_Previous_Files", "فایل‌های قبلی"],
        ["5_Archive", "اسکیل‌های بایگانی‌شده، دسته‌بندی‌شده و قابل بازگردانی"],
    ], [5, 12])
    D.h2("ابزارها (برای وقتی که خودتان بخواهید اجرا کنید)")
    D.para("همهٔ دستورها در پوشهٔ " + os.path.join(SYS, "tools") + " اجرا می‌شوند:")
    D.table(["کار", "دستور"], [
        ["ساخت hubها، جدول مسیریابی و تنظیم نمایش", "python build.py"],
        ["فقط بررسی، بدون تغییر", "python build.py --check"],
        ["ساخت دوبارهٔ همین فایل‌های Word", "python catalogue.py"],
        ["فهرست اسکیل‌های یک دسته", "python manage.py list finance"],
        ["بررسی امنیتی و تکراری بودن یک اسکیل", "python manage.py scan <folder>"],
        ["نصب اسکیل بررسی‌شده", "python manage.py install <folder>"],
        ["بایگانی", "python manage.py archive NAME"],
        ["بازگرداندن", "python manage.py restore NAME backend"],
    ], [7, 10])
    D.para("فایل‌های hub را دستی ویرایش نکنید؛ با هر build.py از روی registry.json بازنویسی می‌شوند. برای تغییر، registry را عوض کنید یا به skill-manager پیام بدهید.")

    D.h1("۷. نوشتن مقاله، پایان‌نامه و کتاب با روش خودتان")
    D.para("پرامپت‌های شما به هشت اسکیل نوآروند و دو اسکیل پایان‌نامه تبدیل شده‌اند. نسخهٔ اصلی آن‌ها در پوشهٔ my-skills است و فایل‌های Word اصلی‌تان دست‌نخورده مانده‌اند. "
           "فهرست تغییر و اصلاح‌ها در فایل CHANGES.md هر اسکیل آمده است.")
    D.table(["اسکیل", "کار", "جملهٔ نمونه"], [
        ["novarvand-Article-TopicSearch", "موضوع و عنوان مقاله؛ خودش می‌گردد یا پرامپت Scopus AI و دیگر پایگاه‌ها را می‌دهد", "برای رشتهٔ مدیریت مالی چند موضوع مقالهٔ Q1 پیشنهاد بده"],
        ["research-topic-finder", "موضوع پایان‌نامه و رساله", "برای دکتری مدیریت چند موضوع رساله بده"],
        ["novarvand-Article-Thesiss", "استخراج مقاله از پایان‌نامه، فقط با دادهٔ همان پایان‌نامه", "از این پایان‌نامه یک مقاله دربیاور"],
        ["novarvand-Article-Writing", "نگارش علمی و انسانی مقاله، بررسی منبع، DOI و تکرار", "این بخش مقاله را فارسی و روان بازنویسی و منابعش را بررسی کن"],
        ["novarvand-Book-Writing", "نگارش علمی و انسانی فصل‌های کتاب", "فصل دوم را با لحن کتاب دانشگاهی بنویس"],
        ["novarvand-Article-Structure", "ساختار مقاله به تفکیک ۱۰ رشته و نوع، تغییر و قفل آن، سپس نگارش بخش‌به‌بخش از نتایج", "از نتایج این پروژه یک مقالهٔ مهندسی بنویس، نسخهٔ مفصل"],
        ["thesis-writer", "نگارش پایان‌نامه یا رساله فصل‌به‌فصل", "فصل دوم پایان‌نامه‌ام را بنویس"],
        ["novarvand-Book-TopicSearch", "موضوع و عنوان کتاب با بررسی کتاب‌های رقیب", "برای یک کتاب آموزشی هوش مصنوعی چند عنوان بده"],
        ["novarvand-Book-Thesiss", "تبدیل کامل پایان‌نامه به کتاب", "این رساله را به کتاب وزیری ۲۰۰ صفحه‌ای تبدیل کن"],
        ["novarvand-Book-Structure", "فصل‌بندی کامل، صفحه و فونت و قطع، نگارش فصل‌ها و فایل Word", "می‌خواهم یک کتاب آموزشی دربارهٔ یادگیری ماشین بنویسم"],
    ], [4.5, 7.5, 5])
    D.para("دیگر لازم نیست پیام‌ها را کپی کنید: مشخصات، نقشهٔ مرجع (پس از تأیید شما قفل می‌شود)، یادداشت پیوستگی و هر بخش به‌صورت فایل در پوشهٔ پروژه "
           "(paper/، thesis/ یا book/) ذخیره می‌شود و کار هر وقت که برگردید از همان‌جا ادامه پیدا می‌کند.")
    D.para("برای تغییر قواعد، فقط فایل‌های پوشهٔ my-skills را ویرایش کنید (یا به skill-manager بگویید). مثلاً قواعد مشترک نگارش مقاله در یک فایل است و همه‌جا اثر می‌کند:")
    D.code(os.path.join(SYS, "my-skills", "novarvand-Article-Structure", "references", "writing-rules.md"))

    D.h1("۸. نصب روی سیستم دیگر")
    D.para("پوشهٔ " + SYS + " یک بستهٔ کامل و قابل‌حمل است: فهرست اسکیل‌ها، اسکیل‌های خودتان، منبع دقیق هر اسکیل، فهرست پلاگین‌ها و کانکتورها، و نصب‌کننده.")
    D.bullet("پوشه را (با فلش، فضای ابری یا گیت‌هاب) به سیستم دیگر ببرید.")
    D.bullet("به Claude یا Codex آن سیستم بگویید: «فایل INSTALL.md در این پوشه را بخوان و سیستم اسکیل را نصب کن». خودش می‌پرسد برای Claude، Codex یا هر دو.")
    D.bullet("یا خودتان در همان پوشه اجرا کنید:")
    D.code("python install.py --target both")
    D.code("python install.py --target claude")
    D.code("python install.py --target codex")
    D.bullet("بدون اینترنت: اگر فایل snapshot در پوشهٔ dist باشد، همهٔ اسکیل‌ها از همان نصب می‌شوند:")
    D.code("python install.py --target both --snapshot dist\\skills-snapshot-YYYY-MM-DD.zip")
    D.bullet("در پایان، فایل INSTALL_REPORT.md می‌گوید چه نصب شد و کدام پلاگین‌ها و کانکتورها (فیگما، ElevenLabs، جست‌وجوی مقاله و ...) را باید خودتان وصل کنید. رمز و کلید API هیچ‌وقت در بسته ذخیره نمی‌شود.")
    D.bullet("در حالت فقط Codex، پلاگین‌های Claude در دسترس نیستند و هماهنگ‌کننده‌ها از اسکیل بعدی همان مرحله استفاده می‌کنند.")
    D.para("برای به‌روز نگه‌داشتن بسته روی همین سیستم (پس از افزودن یا حذف اسکیل) کافی است به skill-manager بگویید «بسته را به‌روز کن»؛ یا اجرا کنید:")
    D.code("python tools\\lock.py")
    D.code("python tools\\snapshot.py")

    D.h1("۹. نکته‌ها")
    D.bullet("پس از تغییر اسکیل‌ها، Claude Code را یک بار ببندید و باز کنید (یا جلسهٔ تازه باز کنید) تا فهرست تازه را ببیند.")
    D.bullet("کارهای پولی (تولید ویدیو، API، استقرار) همیشه پیش از اجرا تأیید شما را می‌خواهد.")
    D.bullet("استودیوی مالی تحلیل و آموزش است، نه توصیهٔ شخصی سرمایه‌گذاری؛ هیچ معامله‌ای انجام نمی‌دهد.")
    D.bullet("چند اسکیل پژوهشی (academic-paper و هم‌خانواده‌ها) مجوز CC BY-NC دارند: برای استفادهٔ شخصی و دانشگاهی آزاد، برای فروش تجاری نه.")
    D.bullet("ابزارهای محلی ویدیو در G:\\AI_Tools هستند و به آن‌ها دست زده نشده است.")
    D.save(os.path.join(GUIDES, "۱_راهنمای_شروع_و_استفاده.docx"))


def changes_doc():
    """Collect CHANGES.md of the user's own skills into one Word file for review."""
    my = os.path.join(SYS, "my-skills")
    files = [(n, os.path.join(my, n, "CHANGES.md")) for n in sorted(os.listdir(my)) if os.path.isfile(os.path.join(my, n, "CHANGES.md"))]
    if not files:
        return
    D = Doc("تغییرات اعمال‌شده در پرامپت‌های شما", "برای بررسی و تأیید — فایل‌های Word اصلی دست‌نخورده‌اند")
    D.para("هر ردیف یک اصلاح است. اگر با ردیفی موافق نیستید، شماره و نام اسکیل را بگویید تا برگردانده شود.")
    for name, path in files:
        D.h1(name)
        rows, header = [], None
        for line in open(path, encoding="utf-8"):
            line = line.strip()
            if line.startswith("|") and not re.match(r"^\|[\s:|-]+\|$", line):
                cells = [c.strip().replace("`", "") for c in line.strip("|").split("|")]
                if header is None:
                    header = cells
                else:
                    rows.append(cells)
            elif line.startswith("|"):
                continue
            else:
                if header and rows:
                    D.table(header, [r + [""] * (len(header) - len(r)) for r in rows])
                    header, rows = None, []
                if line.startswith("#"):
                    D.h2(line.lstrip("# "))
                elif line:
                    D.para(line.replace("`", "").replace("**", ""))
        if header and rows:
            D.table(header, [r + [""] * (len(header) - len(r)) for r in rows])
    D.save(os.path.join(GUIDES, "۳_تغییرات_پرامپت‌های_مقاله_و_کتاب.docx"))


if __name__ == "__main__":
    r = load()
    guide(r)
    catalogue(r)
    changes_doc()
