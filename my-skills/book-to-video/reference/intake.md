# Intake — پرسش‌نامهٔ شروع

Ask all missing items in ONE Persian message, numbered, default in brackets. Accept "پیش‌فرض" for all defaults. Then write `00_settings.json` and `00_تنظیمات.md`.

| # | سؤال (Persian, as asked) | key | options | default |
|---|---|---|---|---|
| 1 | فایل کتاب و فصل‌بندی آن کجاست؟ | book.path, book.chapters | path; chapter list or "auto from TOC" | — (required) |
| 2 | کدام فصل(ها) را الان بسازیم؟ | chapters_now | e.g. [1] | [1] |
| 3 | مخاطب کیست؟ | audience | general / student / expert / teen | student |
| 4 | هر ویدیو حدوداً چند دقیقه؟ | episode_minutes | 1–10, or "auto" | 4 |
| 5 | قاب تصویر؟ | aspect | 16:9 / 9:16 / both | 16:9 |
| 6 | سبک بصری؟ | style | glass-dark / clean-light / blueprint / chalkboard | glass-dark |
| 7 | صدا با چه بسازیم؟ | voice.engine | moss-local (free, offline) / edge-tts (free, cloud: text goes to Microsoft) / elevenlabs (paid) / user-recording / none | moss-local |
| 8 | صدای مرجع یا گوینده؟ | voice.ref, voice.name, voice.rate | a clean 5–15 s Persian wav; ElevenLabs voice id; rate % | none → engine default |
| 9 | زیرنویس بگذاریم؟ | subtitles.enabled | yes / no | yes |
| 10 | اندازهٔ زیرنویس؟ | subtitles.size | medium (46px) / large (58px) / xlarge (70px) at 1080p | large |
| 11 | جای زیرنویس؟ | subtitles.position | bottom / lower-middle | bottom |
| 12 | کلمهٔ در حال گفتن برجسته شود؟ | subtitles.highlight | yes / no | no |
| 13 | تصاویر از کجا؟ | images.source | code-only / book-figures / generated | code-only + book-figures |
| 14 | تصاویر ساختنی با چه ابزاری؟ | images.tool | codex / comfyui-local / higgsfield (paid) / user | codex |
| 15 | موسیقی و افکت؟ | audio.music, audio.sfx | none / soft-free / generated-paid ; sfx on/off | soft-free, sfx on |
| 16 | بخش‌های اضافه؟ | extras | quiz, recap, intro-outro, vertical-short, thumbnail | recap, intro-outro, thumbnail |
| 17 | حالت تأیید؟ | approval | every-gate / fast | every-gate |
| 18 | عنوان سری و نام کانال/نویسنده روی تیتراژ؟ | brand.title, brand.credit | text | book title |

## 00_settings.json schema

```json
{
  "book": {"path": "", "title": "", "chapters": [], "owner_is_user": true},
  "chapters_now": [1],
  "audience": "student",
  "episode_minutes": 4,
  "aspect": "16:9",
  "style": "glass-dark",
  "voice": {"engine": "moss-local", "ref": null, "name": null, "rate": 0},
  "subtitles": {"enabled": true, "size": "large", "position": "bottom", "highlight": false},
  "images": {"source": ["code", "book"], "tool": "codex"},
  "audio": {"music": "soft-free", "sfx": true},
  "extras": ["recap", "intro-outro", "thumbnail"],
  "approval": "every-gate",
  "brand": {"title": "", "credit": ""}
}
```

Subtitle sizes are for 1920×1080; scale by height for other sizes. Subtitle band: bottom 22% of the frame when enabled; no other content may sit there.
