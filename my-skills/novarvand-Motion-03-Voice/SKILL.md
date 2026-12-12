---
name: novarvand-Motion-03-Voice
description: "نوآروند، موشن‌گرافیک، مرحلهٔ ۳: ساخت صدای گوینده (بدون لیپ‌سینک) با ElevenLabs، مدل فارسی رایگان روی سیستم، یا صدای ضبط‌شدهٔ کاربر، و استخراج زمان هر خط و کلمه. Voice-over stage: picks the engine, shows the cost first, generates line by line, checks words and loudness, writes timing.json for the animation. Triggers: صدای موشن، گوینده برای موشن، وویس موشن، نریشن با ایلون لبز، صدا بساز برای ویدیو؛ motion voice-over, narration audio, ElevenLabs narration timing. Not for dubbing or film dialogue (audio-studio)."
---

# Novarvand - Motion - 03 - Voice

Input: approved script lines. Output in `motion/03_voice/`: `lines.json`, `lines/L01.wav…`, `narration.wav`, `timing.json`. Voice only: no face, no lip-sync.

## Show first (Persian, one line)
«نوآروند، موشن، مرحلهٔ ۳ از ۴: صدا | قبلی: `novarvand-Motion-02-Storyboard` | بعدی: `novarvand-Motion-04-Build`»

## Step 1 - Engine (the owner decides)

| سیستم | هزینه | نکته |
|---|---|---|
| ElevenLabs | پولی (اعتبار حساب) | طبیعی‌ترین گزینه؛ متن به سرویس آنلاین می‌رود |
| مدل فارسی محلی (MOSS) | رایگان، آفلاین | آهسته‌تر، ممکن است لهجهٔ کمی داشته باشد؛ برای نسخهٔ آزمایشی عالی |
| ضبط خود کاربر | رایگان | یک فایل برای هر خط، یا یک فایل بلند |
| هر سیستم دیگر | به انتخاب کاربر | فایل صوتی خط‌به‌خط بدهد، بقیهٔ مسیر یکسان است |

Good habit: build the first preview with the free local voice, and pay once, for the final text.

- **ElevenLabs:** use the ElevenLabs connector if connected, otherwise the `elevenlabs-text-to-speech` skill. Check in the model list **now** that the chosen model supports the language; for Persian use v3 or a newer one that lists it. Multilingual v2 does not list Persian, so do not rely on it. Show characters, model, voice and estimated credits; generate only after a clear yes; the yes covers that text once, not retries. Never type or store an API key for the owner.
- **Local MOSS:** follow `book-to-video/reference/voice.md` (script `book-to-video/scripts/tts_moss.py`). If the model is not on this computer, ask before downloading.
- **Cloned voice:** only with the voice owner's permission, confirmed in chat.

## Step 2 - Text for the ear
Write `lines.json` as `[{"id":"L01","text":"…","pause_after":0.4}]`, same IDs as the script. Spell out numbers, dates, units, symbols and Latin abbreviations as they are said. Add diacritics only where a word can be misread. Pauses: 0.4 s normal, 0.6 s after a question, 0.8-1.2 s before the turn and the end.

Make **one sample line** first, the one with the hardest word, and let the owner hear it. Then make the rest.

## Step 3 - Check and time
1. Every file opens, has sound, is not cut at the start or end.
2. Transcribe each line and compare with the text; list differing words. A machine transcript is a hint, not proof.
3. Join with the pauses; loudness −16 LUFS, true peak at most −1.5 dBTP.
4. Write `timing.json`: `{"duration":…, "lines":[{"id":"L01","start":…,"end":…,"words":[{"w":"…","s":…,"e":…}]}]}`. Words come from the engine's own timestamps or from Whisper; mark estimated values with `"est": true`.
5. Compare with the storyboard. If real length differs more than 10%, give two choices: shorten named lines, or change shot lengths. Do not speed the voice up more than 5%.

## Gate
Give the file to listen to, the total length and the list of doubtful words. Ask: «صدا تأیید است؟» You cannot judge by ear: say that listening quality is the owner's call. Record what was paid in `state.json → spent`. Redo only the lines that were changed.
