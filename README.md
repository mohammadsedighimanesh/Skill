<div dir="rtl">

# SkillClaude: بستهٔ اسکیل‌ها برای Claude Code و Codex

- **۶۹۳ اسکیل در ۱۵ دسته**، هر دسته با یک هماهنگ‌کنندهٔ خودکار
- **سیناتک (CinaTech):** ساخت فیلم با هوش مصنوعی از ایده تا انتشار، در ۱۲ مرحله
- **نوآروند (Novarvand):** ۲۴ اسکیل برای مقاله، کتاب، موشن‌گرافیک، فرانت، بک‌اند، اپلیکیشن، مالی و بازاریابی
- **`skill-manager`:** افزودن، کنار گذاشتن و برگرداندن اسکیل با پیام

**راهنمای کامل (نصب، استفاده و فهرست همهٔ اسکیل‌ها): [docs/راهنمای_جامع.docx](docs/راهنمای_جامع.docx)**

## نصب

پیش‌نیاز: Python نسخهٔ 3.9 یا بالاتر، Git و یکی از Claude Code یا Codex. دستورها را یکی‌یکی در PowerShell بزنید.

```powershell
$env:GIT_LFS_SKIP_SMUDGE = "1"
```
```powershell
git clone https://github.com/mohammadsedighimanesh/Skill.git C:\SkillClaude\0_System
```
```powershell
cd C:\SkillClaude\0_System
```
```powershell
python install.py --target both --tools
```

برای نصب فقط روی یکی، به‌جای `both` بنویسید `claude` یا `codex`. بعد از نصب، برنامه را ببندید و باز کنید. نتیجه در `INSTALL_REPORT.md` نوشته می‌شود.

## به‌روزرسانی

```powershell
cd C:\SkillClaude\0_System
```
```powershell
git pull
```
```powershell
python install.py --target both --update-own --tools
```

## شروع

کارتان را عادی بنویسید، مثلاً «می‌خواهم با سیناتک یک فیلم کوتاه بسازم». یا نام را بزنید: `/cinatech-00-studio` یا `/novarvand-Article-TopicSearch`. در Codex به‌جای `/` علامت `$` بگذارید.

## محتوای مخزن

| مسیر | محتوا |
|---|---|
| `docs/` | راهنمای جامع |
| `INSTALL.md` | دستور نصب برای خود Claude و Codex |
| `install.py` | نصب‌کننده |
| `registry.json` | فهرست اصلی دسته‌ها، مرحله‌ها و اسکیل‌ها |
| `lock.json` | محل دانلود هر اسکیل |
| `connectors.json` | پلاگین‌ها و اتصال‌ها |
| `my-skills/` | اسکیل‌های خود سیستم، از جمله سیناتک و نوآروند |
| `vendor/` | اسکیل‌هایی که از خود مخزن کپی می‌شوند |
| `tools/` | ابزارهای ساخت و نگه‌داری |
| `dist/` | فایل‌های بزرگ آفلاین (Git LFS) |

</div>
