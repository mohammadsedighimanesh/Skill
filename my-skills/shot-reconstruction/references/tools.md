# گردش کار افزونه‌های دوربین و نور

در Windows و Blender 5.3.1 با Perspective Match 1.0.1، fSpy 1.0.3 نسخهٔ ویندوز و واردکنندهٔ 1.0.3 آن، LeoMoon LightStudio 3.2.1 آزموده شده است. اسکریپت‌های زیر را در PowerShell از ریشهٔ اسکیل اجرا کن. باینری‌ها همراه ZIP اسکیل نیستند. اگر ابزاری در دسترس نیست، دلیل و بخش اجرا نشده را اعلام و از مسیر پایه استفاده کن. عکس را محلی نگه دار. اسکریپت‌های Blender فقط روی کپی فرایند پس‌زمینه اجرا شوند. در پوشهٔ تازه خروجی بگیر.

## ورودی و کنترل

از run.py یک شات پایه بساز. برای حداقل سه نقطهٔ متمایز در مختصات جهان role برابر fit و برای نقاط کنارگذاشته‌شده role برابر validation تعیین کن. مختصات هندسی را با position بنویس. حالت uvd برای برازش مجاز نیست. روی اشیای ثابت شناسه یکسان نگه دار. اگر قبلاً برای اصلاح از نقطه استفاده شد آن را refit بنام. فوکوس و مرکز تصویر را بررسی کن. در نمونهٔ تک‌نقطه‌ای محور عمق +Y، افق تراز، سنسور افقی ۳۶ و مرکز بدون shift فرض شده است. مثال references/lines-room.json صرفاً برای همان عکس است. دو خط هم‌جهت با عمق در کف یا سقف را براساس عکس واقعی انتخاب کن. segments شامل دو جفت نقطهٔ [u,v] از بالا چپ در بازهٔ صفر تا یک، origin مبدأ در قاب و lenses فهرست لنزهای فرضی است. از آن برای قاب‌های چرخیده یا دارای شیفت یا اعوجاج شدید استفاده نکن.

    $b = "C:\Program Files\Blender Foundation\Blender 5.3\blender.exe"
    $job = "D:\example"
    $base = "$job\base"
    $lines = "$job\lines.json"
    & $b -b --offline-mode --disable-autoexec "$base\shot.blend" --python-exit-code 1 -P scripts/detectcam.py -- "$job\detected.json"

اگر ok درست بود، محور، خطوط و ماتریس پیشنهادی را با قاب تطبیق بده. برای نمای دارای دو یا سه نقطهٔ گریز معتبر، از پنل Perspective و Detect Lines و مقیاس معلوم استفاده کن و نسخهٔ جدا ذخیره کن. اگر نتیجه رد شد دلیل را حفظ کن و خطوط را دستی تعیین کن. تک‌نقطه‌ای بودن به‌تنهایی فاصلهٔ کانونی را تعیین نمی‌کند.

## حل تک‌نقطه‌ای و بررسی متقابل

    python -B scripts/fspy_solve.py "$base\reference.png" $lines "$job\spy" --lens 28
    & $b -b --offline-mode --disable-autoexec "$base\shot.blend" --python-exit-code 1 -P scripts/calibrate.py -- $lines "$job\candidates" "$job\spy\camera.fspy"

در صورت جابه‌جایی برنامه از --exe استفاده کن. fSpy CLI از مختصات خطوط و ابعاد عکس استفاده می‌کند. camera.fspy یک واسط محلی برای واردکننده است. دوربین خام مقیاس مطلق ندارد. calibrate.py دوربین را وارد می‌کند و برای هر گزینه، با جهت و لنز ثابت، مکان را به روش کمترین مربعات از fit برآورد می‌کند. برای پروژهٔ خارجی fSpy، فقط عکس یکسان، افقی، مبدأ و محورها و مرکز سازگار مجاز است. اگر فایل آخر را حذف کنی فقط Perspective Match اجرا می‌شود. عدد لنز را از مثال کپی نکن. توافق دو روش با شواهد مشترک صحت مستقل نیست.

    python -B scripts/run.py "$base\reference.png" "$job\candidates\PM-28.json" "$job\pm" --blender $b
    python -B scripts/run.py "$base\reference.png" "$job\candidates\fSpy.json" "$job\fs" --blender $b
    python -B scripts/compare.py $base "$job\pm" "$job\fs"

نام فایل را با لنز آزمایشی تطبیق بده. برای مقایسه از عکس اولیه با همان crop استفاده کن یا هنگام استفاده از reference.png فیلد crop را از کپی مشخصات حذف کن. هر اجرا در پوشهٔ جدید. برنده را پیش از دیدن validation با شواهد هندسی و fit تعیین کن. اگر اعتبارسنجی ضعیف‌تر شد، خروجی پایه را حفظ کن. تغییر هندسه را جدا بسنج.

## LeoMoon

    & $b -b --offline-mode --disable-autoexec "$base\shot.blend" --python-exit-code 1 -P scripts/studio.py -- "$job\lightA"
    & $b -b --offline-mode --disable-autoexec "$base\shot.blend" --python-exit-code 1 -P scripts/studio.py -- "$job\lightB" "$job\lightA\studio.lls"
    python -B scripts/compare.py $base "$job\lightA" "$job\lightB"

ورودی Cycles و بدون استودیوی قبلی باشد. دستور اول یک نور آزمایشی تازه اضافه می‌کند. برای بازسازی هدفمند در studio.blend جهت، سطح تابنده، انرژی و رنگ را براساس شاهد تنظیم و پروفایل خروجی جدید بگیر. دستور دوم پروفایل را به نسخه‌ای دیگر از همان صحنه اضافه می‌کند. نورهای بومی صحنه در فایل lls ذخیره نمی‌شوند. نوردهی، دوربین و چیدمان را ثابت نگه دار، تصویر و سایه‌ها را ببین و مقایسه کن. خروجی compare.py میانگین قدرمطلق اختلاف کانال‌های RGB و روشنایی نمایشی در بازهٔ ۰ تا ۲۵۵ است. میانگین خطای نقاط بر حسب پیکسل است. هیچ کدام به‌تنهایی معیار تأیید راکورد نیست. قواعد قفل و تداوم SKILL.md همچنان اعمال می‌شوند.
