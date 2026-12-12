# -*- coding: utf-8 -*-
"""Persian guide of the curated set: docs/راهنمای_مجموعه_گلچین.md and a Word copy in 1_Guides."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import catalogue as K

GO = [("فیلم", "film-studio", "filmguard ← sw-story-structure ← shotlist-and-visual-breakdown ← cinematic-video-prompting ← continuity-check و video-qa"),
      ("موشن‌گرافیک", "motion-studio", "novarvand-Motion-00-Studio ← داستان ← استوری‌برد ← صدا ← ساخت با hyperframes"),
      ("مقاله و پایان‌نامه", "research-studio", "novarvand-Article-TopicSearch ← literature-review ← novarvand-Article-Structure ← academic-paper-reviewer"),
      ("کتاب", "book-studio", "novarvand-Book-TopicSearch ← novarvand-Book-Structure (علمی) یا story-init ← chapter-writing (داستان)"),
      ("طراحی UI/UX و فرانت", "frontend-studio", "novarvand-Frontend-Design (سبک شیشه‌ای، اپلی و …) ← novarvand-Frontend-Build"),
      ("بک‌اند", "backend-studio", "novarvand-Backend-Build (پایتون، پایگاه داده) ← novarvand-Backend-Check (امنیت)"),
      ("اپلیکیشن", "app-studio", "novarvand-App-Capacitor یا novarvand-App-Native ← novarvand-App-Release"),
      ("مالی و ریسک", "finance-studio", "novarvand-Finance-Analysis و novarvand-Finance-Risk"),
      ("بازاریابی", "marketing-studio", "novarvand-Marketing-Plan ← novarvand-Marketing-Growth"),
      ("رفع اشکال و کیفیت کد", "خودکار", "systematic-debugging، test-driven-development، writing-plans، verification-before-completion")]
CMDS = [("/film-studio", "فیلم، فیلمنامه، دکوپاژ، پرامپت ویدیو، تدوین", "/film-studio یک فیلم کوتاه ۳ دقیقه‌ای دربارهٔ تنهایی بنویس و شات‌لیستش را بده"),
        ("/motion-studio", "موشن‌گرافیک، ویدیوی توضیحی، لوگو موشن", "/motion-studio یک ویدیوی توضیحی ۳۰ ثانیه‌ای برای محصولم بساز"),
        ("/research-studio", "پژوهش، مقاله، پایان‌نامه، داوری", "/research-studio از نتایج پروژه‌ام یک مقالهٔ مهندسی Q1 بنویس"),
        ("/book-studio", "کتاب علمی، رمان، داستان، ویرایش", "/book-studio فصل اول یک کتاب آموزشی دربارهٔ آمار را طرح‌ریزی کن"),
        ("/frontend-studio", "طراحی UI/UX، سبک اپلی و شیشه‌ای، React، Next.js، PWA", "/frontend-studio یک صفحهٔ فرود شیشه‌ای با Next.js بساز"),
        ("/backend-studio", "API، پایگاه داده، امنیت، استقرار", "/backend-studio API ثبت‌نام و پرداخت را طراحی کن"),
        ("/app-studio", "اپ موبایل و دسکتاپ چندسکویی", "/app-studio یک اپ فروشگاهی با Expo شروع کن"),
        ("/finance-studio", "ارزش‌گذاری، سهام، سبد، مدیریت ریسک", "/finance-studio ارزش‌گذاری DCF این شرکت را انجام بده"),
        ("/marketing-studio", "بازاریابی، سئو، تبلیغات، کپی‌رایتینگ", "/marketing-studio برنامهٔ بازاریابی ۹۰ روزه بنویس")]
OWN = [("/novarvand-Motion-00-Studio", "موشن‌گرافیک از موضوع تا ویدیو"), ("/novarvand-Frontend-Design", "طراحی UI/UX و انتخاب سبک"), ("/novarvand-Frontend-Build", "ساخت سایت و PWA"),
       ("/novarvand-Backend-Build", "سرور، API و پایگاه داده"), ("/novarvand-Backend-Check", "امنیت و آمادگی انتشار سرور"),
       ("/novarvand-App-Capacitor", "یک کد وب برای اندروید و آیفون"), ("/novarvand-App-Native", "اپ با پایتون، Flutter، React Native و دسکتاپ"), ("/novarvand-App-Release", "انتشار در فروشگاه‌ها"),
       ("/novarvand-Finance-Analysis", "تحلیل مالی و ارزش‌گذاری"), ("/novarvand-Finance-Risk", "مدیریت ریسک و بک‌تست"),
       ("/novarvand-Marketing-Plan", "برنامهٔ بازاریابی"), ("/novarvand-Marketing-Growth", "متن، سئو، تبلیغ و رشد"),
       ("/novarvand-Article-TopicSearch", "موضوع و عنوان مقاله"), ("/novarvand-Article-Structure", "ساختار و نوشتن مقاله"),
       ("/novarvand-Article-Writing", "نگارش مقاله و بررسی منابع"), ("/novarvand-Book-Writing", "نگارش کتاب"),
       ("/novarvand-Article-Thesiss", "مقاله از پایان‌نامه"), ("/novarvand-Book-TopicSearch", "موضوع و عنوان کتاب"),
       ("/novarvand-Book-Thesiss", "کتاب از پایان‌نامه"), ("/research-topic-finder", "موضوع پایان‌نامه"),
       ("/thesis-writer", "نوشتن پایان‌نامه فصل به فصل"), ("/novarvand-Book-Structure", "فصل‌بندی و نوشتن کتاب"),
       ("/earshot", "ساخت افکت صوتی رایگان و آفلاین"), ("/sfxwright", "لیست و کنترل افکت‌ها با منبع و مجوز"), ("/openverse-sfx", "افکت واقعی CC0 از Openverse"),
       ("/filmguard", "نظارت سخت‌گیرانهٔ تداوم فیلم"), ("/continuity-check", "بررسی اتصال نماها"), ("/video-qa", "کنترل کیفیت کلیپ"),
       ("/skill-manager", "افزودن، حذف، بایگانی و برگرداندن اسکیل")]
PRINCIPLES = ["در هر مرحلهٔ کار فقط بهترین ۱ تا ۳ اسکیلِ غیرتکراری مانده است.",
              "اسکیلی که یک اسکیل کامل‌تر کارش را پوشش می‌داد، بایگانی شد.",
              "همهٔ اسکیل‌های خودتان (مقاله، پایان‌نامه، کتاب، FilmGuard و …) ماندند.",
              "هیچ چیزی حذف نشده؛ همه در پوشهٔ 5_Archive هستند و با یک پیام برمی‌گردند."]
HOW = ["کارتان را عادی بگویید؛ هماهنگ‌کنندهٔ دسته خودش باز می‌شود (Claude: /film-studio، Codex: $film-studio).",
       "برگرداندن یک اسکیل: «اسکیل X را از بایگانی برگردان» (skill-manager).",
       "افزودن اسکیل تازه: «این اسکیل را بررسی کن و اگر بهتر از موجودی‌هاست اضافه کن: <لینک>».",
       "پلاگین‌های اپ Claude (مثل aws یا databricks) جزو این مجموعه نیستند؛ هر کدام را استفاده نمی‌کنید از بخش Plugins اپ خاموش کنید تا حافظهٔ گفتگو سبک‌تر شود."]


def main():
    r = json.load(open(os.path.join(K.SYS, "registry.json"), encoding="utf-8"))
    cur = json.load(open(os.path.join(K.SYS, "docs", "curation_2026-12-08.json"), encoding="utf-8"))
    S, A = r["skills"], r["archived"]
    n_inst = sum(1 for s in S.values() if not s.get("plugin"))
    sizes = [f"{n_inst} اسکیل نصب‌شده + {len(S) - n_inst} اسکیل پلاگین، در {len(r["domains"])} دسته",
             f"{len(cur['registry'])} اسکیل از دسته‌ها بایگانی شد (تکراری یا کم‌کاربرد)",
             f"{len(cur['extras'])} اسکیل اضافیِ گلچین‌نشده بایگانی شد"]
    D = K.Doc("مجموعهٔ گلچین اسکیل‌ها", "فقط اسکیل‌های اصلی؛ بقیه بایگانی")
    md = ['<div dir="rtl">', "", "# مجموعهٔ گلچین اسکیل‌ها", ""]

    def h(t):
        D.h1(t); md.extend([f"## {t}", ""])

    def bullets(items):
        for i in items:
            D.para("• " + i); md.append("- " + i.replace("<", "‹").replace(">", "›"))
        md.append("")

    def table(head, rows):
        D.table(head, rows)
        md.append("| " + " | ".join(head) + " |"); md.append("|" + "---|" * len(head))
        md.extend("| " + " | ".join(c.replace("|", "/") for c in x) + " |" for x in rows); md.append("")

    h("خلاصه"); bullets(sizes)
    h("دستور هماهنگ‌کننده‌ها")
    bullets(["دستور را در کادر پیام Claude Code بنویسید، بعد یک فاصله و خواسته‌تان.",
             "در Codex به‌جای / علامت $ بگذارید (مثلاً $film-studio).",
             "نوشتن دستور اجباری نیست؛ اگر خواسته را عادی بگویید، هماهنگ‌کننده خودش باز می‌شود."])
    table(["دستور", "برای چه", "نمونه"], [list(x) for x in CMDS])
    h("دستورهای مستقیم پرکاربرد"); table(["دستور", "برای چه"], [list(x) for x in OWN])
    h("قاعدهٔ انتخاب"); bullets(PRINCIPLES)
    h("برای هر کار از کجا شروع کنیم"); table(["کار", "هماهنگ‌کننده", "مسیر پیشنهادی"], [list(x) for x in GO])
    h("چگونه استفاده کنیم"); bullets(HOW)
    h("اسکیل‌های هر دسته")
    domains = [(d["id"], d["title"]) for d in r["domains"]] + [("general", "عمومی (کدنویسی و ابزارها)")]
    for did, title in domains:
        names = sorted(n for n, s in S.items() if s["domain"] == did)
        D.h2(f"{title} ({len(names)})"); md.extend([f"### {title} ({len(names)})", ""])
        table(["اسکیل", "کار"], [[n, (S[n].get("fa") or "") + (" (پلاگین)" if S[n].get("plugin") else "")] for n in names])
    h("بایگانی‌شده‌ها از دسته‌ها")
    for did, title in domains:
        names = [n for n in cur["registry"] if A.get(n, {}).get("domain") == did]
        if names:
            D.h2(f"{title} ({len(names)})"); md.extend([f"### {title} ({len(names)})", ""])
            D.code("، ".join(names)); md.extend([", ".join(f"`{n}`" for n in names), ""])
    md.append("</div>")
    open(os.path.join(K.SYS, "docs", "راهنمای_مجموعه_گلچین.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    D.save(os.path.join(K.GUIDES, "۴_راهنمای_مجموعه_گلچین.docx"))


if __name__ == "__main__":
    main()
