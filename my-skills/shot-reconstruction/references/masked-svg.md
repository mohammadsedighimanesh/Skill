# بافت اختیاری SAM 2 و Unlimited-SVG
برای نقش دوبعدی ساده در مرحله ۳، یا جزئیات تخت روی UV در مرحله ۵. پیش‌فرض خاموش است. ابتدا پوشهٔ آزمایشی تازه بساز. تصویر و فایل قفل‌شده را بازنویسی نکن. هیچ آپلودی لازم نیست.

1. برش PNG و مختصاتش را ذخیره کن. در WSL با ~/venvs/sam2، وزن G:\AI_Tools\SAM2\sam2.1_hiera_tiny.pt و SAM2ImagePredictor برای هر جزء کادر و نقاط مثبت و منفی تعیین کن. خروجی‌ها را با OR ترکیب کن. ماسک خاکستری هم‌اندازهٔ برش بساز. سفید سوژه و سیاه بیرون است. لبه، حفره، جسم جلویی و جزئیات نازک را بررسی کن. بخش پنهان را حدس نزن.
2. در پوشهٔ تازه روی درایو ویندوز از PowerShell اجرا کن. پس از prepare ابتدا ورودی سفید را بررسی کن. فقط SVG محلی تولیدی همین اجرا را به finish بده.

```powershell
$helper='/mnt/c/Users/sedigh/.claude/skills/shot-reconstruction/scripts/masked_svg.py'
wsl.exe -e bash -lc "~/venvs/unlimited-svg/bin/python -B '$helper' prepare photo.png mask.png art"
& 'G:\AI_Tools\Unlimited-SVG\svg.ps1' -Images '.\art-obj.png'
wsl.exe -e bash -lc "~/venvs/unlimited-svg/bin/python -B '$helper' finish art"
```
3. در Blender 5.3 از Preferences > Add-ons افزونهٔ CinaTech Masked SVG Texture را در صورت نیاز روشن کن. File > Import > CinaTech Masked SVG Texture و art-rgba.png یک متریال جدید با تصویر داخلی می‌سازد. برای اجرای بدون رابط از addon_utils.enable("cinatech_svg",default_set=False) و bpy.ops.import_scene.cinatech_masked_svg(filepath=absolute_png) استفاده کن. روی نسخهٔ آزمایشی با UV متناسب و سطح جدا اعمال کن. متریال فعلی را جایگزین نکن. برای گرادیان، use و filter به ورود مستقیم منحنی اعتماد نکن.
4. رنگ و لبه را با برش اصلی و PNG ماسک‌شده مقایسه کن. محوشدگی، هاله، تغییر صورت و نشت پس‌زمینه را در نمای نزدیک و زاویهٔ دوم بررسی کن. اگر کیفیت افت کرد همان PNG ماسک‌شده را نگه دار. بافت را برای نورپردازی واقعی از سایهٔ پخته پاک کن. پیش از تأیید کاربر قفل نکن. پس از تأیید، هش ورودی، ماسک، SVG، RGBA، جای UV و شناسهٔ دارایی را در پروندهٔ پروژه ثبت و همان نسخه را در نماها استفاده کن. تغییر پس از قفل فقط با درخواست تغییر و بازبینی تمام نماهای وابسته مجاز است.
