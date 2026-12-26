"""Make the Word template of the box design: guide page, one ready box of every kind to copy, rules, colour codes, request text.

  python make_box_template.py --out "Box template.docx" [--layout book/layout.json]
"""
import argparse, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from docx.enum.text import WD_ALIGN_PARAGRAPH as AL
from docx.oxml import parse_xml
from docx.shared import Pt
import book_boxes as BB
from book_docx import Book, FA

M = "http://schemas.openxmlformats.org/officeDocument/2006/math"
SAMPLE = {
    "learn": ["- هدف نخست فصل، با فعل روشن: محاسبه کنید، مقایسه کنید، تصمیم بگیرید", "- هدف دوم", "- هدف سوم"],
    "def": ["**نام مفهوم** (معادل انگلیسی در پاورقی) در یک یا دو جمله دقیق. نخست جنس آن را بگویید و بعد آنچه آن را از مفهوم‌های نزدیک جدا می‌کند."],
    "note": ["یک نکته در هر کادر. چیزی را بنویسید که خواننده اگر از یاد ببرد، ادامه فصل را نادرست می‌فهمد."],
    "example": ["فروشگاه «آوا» در یک هفته ۴۰، ۵۰ و ۶۰ سفارش گرفته است. میانگین سفارش هر روز ۵۰ است. نام و عددها ساختگی است."],
    "step": ["1. داده را بنویسید: ۴۰، ۵۰ و ۶۰.", "2. جمع بزنید: ۱۵۰.", "3. بر تعداد تقسیم کنید: ۵۰.", "4. معنا را بگویید: در یک روز معمولی حدود ۵۰ سفارش می‌رسد."],
    "error": ["**نادرست:** میانگین همیشه نماینده خوبی برای داده است.", "**درست:** وقتی داده پرت دارید، میانه را هم گزارش کنید."],
    "iran": ["قانون، بازار یا رویه ایران در دو تا چهار جمله. تاریخ را بنویسید، چون قانون و نرخ تغییر می‌کند.", "منبع: [نام سند، نهاد، سال، نشانی]"],
    "world": ["رویداد واقعی: چه کسی، کجا، چه زمانی و با چه نتیجه‌ای. فقط آنچه منبع گفته است.", "منبع: [نویسنده یا نهاد، سال، عنوان، نشانی]"],
    "desk": ["کدام تصمیم با دانستن این فصل عوض می‌شود؟ پرسشی بنویسید که مدیر بتواند همان را در جلسه بپرسد."],
    "case": ["گام این فصل در نمونه‌ای که از فصل اول شروع شده است: تا اینجا چه داشتیم و اکنون چه به آن افزوده شد."],
    "map": ["فصل پیش چه داد، این فصل چه می‌افزاید و فصل بعد کجا به آن نیاز دارد."],
    "goal": ["مسئله در یک جمله، داده‌ای که دارید و خروجی‌ای که در پایان باید داشته باشید."],
    "tip": ["کاری که در عمل وقت یا هزینه کم می‌کند، با دلیل آن."],
    "insight": ["عدد یا نمودار بالا به زبان ساده چه می‌گوید و چه چیزی را نمی‌گوید."],
    "warn": ["کاری که به داده، هزینه یا امنیت آسیب می‌زند، و راه پیشگیری از آن."],
    "check": ["**پرسش:** یک پرسش کوتاه از همین بخش.", "**پاسخ:** پاسخ در یک یا دو جمله."],
    "answer": ["گزینه درست و دلیل آن؛ و در یک جمله، چرا گزینه نزدیک به آن نادرست است."],
}
REQUEST = [
    "این الگو را روی کتاب پیوست اجرا کن و برای هر مرحله تأیید نگیر.",
    "1. رنگ، نشان و نام کادرها را دقیق از فایل «الگوی رنگ و کادر کتاب» بردار. رنگ یا کادر تازه نساز.",
    "2. متن کتاب را عوض نکن؛ فقط ظاهر آن را تغییر بده. مطلبی را در کادر بگذار که از پیش همان نقش را دارد.",
    "3. کادری را که کتاب برایش مطلب ندارد به کار نبر. «در ایران» و «از دنیای واقعی» بدون تاریخ و منبع نمی‌آید.",
    "4. متن فارسی راست‌به‌چپ و Justify باشد. کد، خروجی، فرمول و متن انگلیسی چپ‌به‌راست و بدون Justify باشد.",
    "5. بندی که با Justify واژه‌هایش از هم دور می‌افتد راست‌چین شود.",
    "6. صفحه راهنمای رنگ‌ها را پیش از مقدمه بگذار و فقط کادرهای همین کتاب را در آن بیاور.",
    "7. در پایان بررسی کن که متن، پاورقی و فرمولی کم نشده باشد و فایل Word و PDF را بده.",
]
CODE = ["orders = [40, 50, 60]", "mean = sum(orders) / len(orders)", "print(mean)"]


def omml():
    r = lambda t: f'<m:r><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr><m:t>{t}</m:t></m:r>'
    sub = lambda a, b: f"<m:sSub><m:e>{r(a)}</m:e><m:sub>{r(b)}</m:sub></m:sSub>"
    return parse_xml(f'<m:oMath xmlns:m="{M}" xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><m:acc><m:accPr><m:chr m:val="\u0305"/></m:accPr><m:e>{r("x")}</m:e></m:acc>{r("=")}'
                     f'<m:f><m:num>{r("1")}</m:num><m:den>{r("n")}</m:den></m:f><m:nary><m:naryPr><m:chr m:val="∑"/><m:limLoc m:val="undOvr"/></m:naryPr><m:sub>{r("i=1")}</m:sub><m:sup>{r("n")}</m:sup><m:e>{sub("x", "i")}</m:e></m:nary></m:oMath>')


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--out", required=True); a.add_argument("--layout")
    o = a.parse_args(); out = Path(o.out)
    if out.exists(): sys.exit(f"Already exists, nothing was changed: {out}")
    conf = {**FA, "lang": "fa", "body_font": "B Mitra", "heading_font": "B Mitra", "h2": 16, "h3": 14}
    if o.layout: conf.update({k: v for k, v in json.loads(Path(o.layout).read_text(encoding="utf-8-sig")).items() if v not in ("", None)})
    b = Book(conf); X = b.boxes
    h = lambda t, n=1, brk=True: setattr(b.par(t, f"Heading {n}").paragraph_format, "page_break_before", n == 1 and brk)
    p = lambda t: setattr(b.par(t, None, AL.LEFT if b.is_ragged(t) else AL.JUSTIFY).paragraph_format, "space_after", Pt(5))
    h(BB.GUIDE_TITLE["fa"], 1, False); p(BB.GUIDE_TEXT["fa"]); X.guide_rows(BB.OWNER)
    p("حل گام‌به‌گام همیشه پس از داده خود می‌آید و می‌توانید آن را با ماشین‌حساب ساده دنبال کنید. هر نامی که با «فرضی» آمده ساختگی است.")
    h("کادرهای تکمیلی"); p("این کادرها برای کتاب‌های فنی و کارگاهی است. هر کدام را که کتاب لازم دارد به صفحه راهنما بیفزایید و بقیه را کنار بگذارید."); X.guide_rows([k for k in BB.KIND if k not in BB.OWNER])
    h("کادرهای آماده برای کپی")
    p("کادر را با نوار آن انتخاب و در کتاب Paste کنید، سپس متن داخل آن را عوض کنید. عرض کادر با صفحه مقصد هماهنگ می‌شود. نام روی نوار را هم می‌توانید دقیق‌تر کنید، مانند «مثال دستی» به‌جای «مثال فرضی».")
    for k in BB.OWNER + [k for k in BB.KIND if k not in BB.OWNER]:
        if k in SAMPLE: X.box(k, SAMPLE[k])
        elif k == "formula": X.formula(omml=omml(), lines=["میانگین: مجموع مقدارها، تقسیم بر تعداد آن‌ها. واحد میانگین همان واحد داده است."])
    h("کد، خروجی و جدول", 2)
    X.listing("code", CODE, "کد ۱-۱: محاسبه میانگین"); X.listing("output", ["50.0"], "خروجی کد ۱-۱")
    X.bar("table", "جدول ۱-۱: میانگین و میانه"); b.table([["شاخص", "کاربرد", "ضعف"], ["میانگین", "داده یکنواخت", "به داده پرت حساس است"], ["میانه", "داده دارای پرت", "بیشتر مقدارها را نادیده می‌گیرد"]])
    h("قاعده‌های متن و تراز")
    X.bar("table", "جدول ۱-۲: تراز هر نوع متن")
    b.table([["نوع متن", "جهت", "تراز"], ["متن روان فارسی", "راست به چپ", "Justify"], ["بندی که واژه‌هایش از هم دور می‌افتد", "راست به چپ", "راست‌چین"], ["عنوان، نوار کادر و فهرست نشانه‌دار", "راست به چپ", "راست‌چین"],
             ["کد و خروجی", "چپ به راست", "چپ‌چین"], ["فرمول", "چپ به راست", "وسط"], ["بند انگلیسی", "چپ به راست", "چپ‌چین"]])
    for t in ["- در هر صفحه یک یا دو کادر کافی است. متن اصلی بیرون کادر می‌ماند.", "- هر کادر یک مطلب دارد و بهتر است از هشت سطر بلندتر نشود.", "- دو کادر پشت سر هم نیاید، مگر «مثال فرضی» و «حل گام‌به‌گام».",
              "- رنگ هر کادر در همه فصل‌ها ثابت است و برای زیبایی عوض نمی‌شود.", "- «در ایران» و «از دنیای واقعی» همیشه تاریخ و منبع دارد."]:
        b.par("■ " + t[2:], "Box Item", AL.LEFT)
    h("کد رنگ‌ها"); X.bar("table", "جدول ۱-۳: رنگ نوار و زمینه هر کادر")
    b.table([["کادر", "رنگ نوار", "رنگ زمینه"]] + [[v[2], "#" + v[0], "#" + v[1]] for v in BB.KIND.values()] + [["عنوان فصل: نوار و خط زیر آن", "#" + BB.NAVY, "#" + BB.SKY]])
    for r in b.doc.tables[-1].rows[1:]:                         # every code on its own colour
        for c, white in ((r.cells[1], True), (r.cells[2], False)):
            q = c._tc.tcPr.find(BB.qn("w:shd")); q.set(BB.qn("w:fill"), c.text.strip("#")); c.paragraphs[0].alignment = AL.CENTER
            for run in c.paragraphs[0].runs if white else (): run.font.color.rgb = BB.RGBColor(255, 255, 255)
    h("متن آماده درخواست"); p("این متن را همراه همین فایل و فایل کتاب بفرستید.")
    for t in REQUEST: b.par(t, "Box Item" if t[0].isdigit() else None, AL.LEFT).paragraph_format.space_after = Pt(4)
    out.parent.mkdir(parents=True, exist_ok=True); b.doc.save(out); print(out)


if __name__ == "__main__":
    main()
