---
name: cinatech-04-voice
description: "سیناتک، مرحلهٔ ۴ از ۱۱: گفتار. CinaTech hub (speech). Produces a lockable voice performance for every dialogue line with exact timing in frames - performance direction, a pronunciation sheet, one take per permission, local transcription check and the owner's listening. Open after script lock and cinatech-02-route (feasibility); runs in parallel with cinatech-03-assets; followed by cinatech-05-previs (board). N/A for silent films. Triggers - گفتار، دیالوگ صوتی، گوینده، اجرای صوتی، تلفظ، اعراب، قفل جمله، صدای راهنما."
---

# گفتار — cinatech-04-voice

## کنترل اجباری قسمت از ابتدا و ادامهٔ کار
برای پروژهٔ سیناتک، حتی اگر مستقیماً از وسط کار وارد شدی، ابتدا ../cinatech-tool-state/references/audit-guide.md را بخوان. پس از بررسی قفل و وضعیت، در شروع، قبل و بعد هر کار و به درخواست «از اول چک کن» دستور python -B ~/.claude/skills/cinatech-tool-state/scripts/episode_audit.py EPISODE را با مسیر واقعی اجرا کن. برای قسمت قدیمی شواهد ثبت‌نشده را از اول بازرسی و پس از تأیید ثبت کن. جدول تیک‌دار و نخستین نقص و اصلاح لازم را به فارسی نشان بده. قبولی واقعی را با --record و شواهد ثبت کن. هیچ خروجی تأییدنشده تیک ندارد. پیش از ویدیو --before-video اجباری است. قفل کل تصاویر قسمت بر استثنای پایلوت همان قسمت مقدم است. برای VACE به ../shot-reconstruction/references/vace-local.md رجوع کن.


Answer the owner in Persian. Keep skill names, file names, IDs and statuses in English.

This hub turns each locked dialogue line (`LINE-045`) into a voice take that the owner has heard and locked, with its duration in frames. The animatic, the shot durations and later lip work all depend on these locked takes.

## Stage line (always show first)

Begin the first reply of this hub, and every report, with this one line in Persian, filling in the entry name when the hub has entries:

> **سیناتک، مرحلهٔ ۴ از ۱۱: گفتار** | قبلی: ۳ شخصیت، لباس و مکان | بعدی: ۵ استوری‌برد و چیدمان Blender

Add ✓ after the previous stage only if state records its acceptance. The number is the order of first use; if the real next hub differs (see "Next hub" below), write the real one.

## Not this hub's job

- Mix, sound effects, music: `cinatech-09-sound`.
- Lip sync: `cinatech-08-post`, entry `finish`.
- Rewriting a line: `cinatech-01-development` (a text change after lock triggers STALE).
- Choosing the audio strategy (separate voice, the video model's own audio, human recording): `cinatech-02-route`, entry `feasibility`.

## Before you start

- Open `filmguard` and keep it active.
- Open `cinatech-tool-state` (read `~/.claude/skills/cinatech-tool-state/SKILL.md`; Codex uses the same path) and run its "session start" procedure: lock, `validate`, read `state/project_state.json`. If you are not the coordinator, you are a worker: write only inside your own handoff folder and report.
- Prerequisites of this hub:
  - Script lock with line IDs. Missing: go to `cinatech-01-development`; do not voice an unlocked draft.
  - Audio strategy from `cinatech-02-route` entry `feasibility`. Missing: go to `cinatech-02-route`; do not pick a strategy here.
  - For any cloned, changed or real person's voice: a consent row in `state/rights.csv`. Missing: the hub is BLOCKED for that voice until the owner supplies the consent.

## Steps

| # | Step | Skill to open | Condition | Output |
|---|---|---|---|---|
| 1 | Performance direction per line: intention, tempo, pauses, emotional level, who speaks to whom | `direct-performance` | always | direction column in `lines.csv` |
| 2 | Pronunciation and diacritics sheet | internal method A | always for Persian; any language with ambiguous spelling | `04_voice/pronunciation_vNN.csv` |
| 3 | Read the live model list and choose the voice and model | `elevenlabs-text-to-speech` | synthetic speech was chosen in the audio strategy | chosen voice and model recorded with date and interface |
| 4 | Generate one take | `elevenlabs-text-to-speech` | decisions 3 and 4 given for this request | `04_voice/LINE-NNN/takeA1.wav` |
| 5 | Check: local transcription against the line text | internal method B (faster-whisper) | always | transcript and diff per take |
| 6 | Owner listens to the take and locks the line | internal method C | step 5 done | selected take, duration in frames, hash in `lines.csv` |

### Persian rule (applies to every language, mandatory for Persian)

- The TTS model is read live from the ElevenLabs model list at the time of work. Never hard-code a model name in this hub, in a prompt template or in a script; record the name that was actually read, with the date and the interface it was read from.
- Whether a given model speaks Persian well is UNVERIFIED until a sample has been generated and heard on this project.
- A correct transcript does not prove correct pronunciation. Stress, ezafe, vowel length and tone are judged only by ear. The owner must listen to every line.

### Internal method A — pronunciation and diacritics sheet

1. For each line list the words that can be read two ways: missing short vowels, ezafe, names, foreign words, numbers, abbreviations.
2. Write the intended reading with diacritics (and a Latin transliteration if useful), plus stress and pause marks.
3. Prepare the text that will actually be sent to the model (with diacritics or respelling). Keep it next to the original line; the script text itself is not changed.
4. Show the sheet to the owner for any word you are not sure of. Do not guess a name.

### Internal method B — local transcription check

1. Transcribe the take locally with faster-whisper (no upload, no cost). If it is not installed, report BLOCKED for this check and tell the owner; do not switch to a cloud service on your own.
2. Compare the transcript with the line text; list missing, added and changed words.
3. Measure the duration with `ffprobe` and convert it to frames at the project frame rate.
4. A mismatch is a FAIL candidate. A match is only "text agrees": the take stays UNVERIFIED until the owner has listened.

### Internal method C — listening and line lock

1. Give the owner the file path of each take, with the line text and the direction note.
2. Record the owner's verdict per line: accepted, or the exact defect (word, stress, tempo, emotion).
3. On acceptance write the selected take, duration in frames and hash (`state_check.py hash`) into `lines.csv` and ask the coordinator to record the lock.

## Conditional skills

| Skill | Open only when |
|---|---|
| `elevenlabs-speech-to-text` | cloud transcription is wanted instead of the local default; only with decision 3 for those files |
| `voice-isolator` | a recording is contaminated with noise or music |
| `voice-changer` | a human performance is to be given the character's voice; needs the voice owner's consent |

## Ask the owner

- Which voice for each character (from the options actually listed by the tool).
- The reading of doubtful words in the pronunciation sheet.
- Consent evidence for any cloned, changed or real person's voice.
- The listening verdict for every line.

## Never ask

Anything already in `state/project_state.json`: the audio strategy, the script version, frame rate, budget ceiling, destination.

## Outputs

- `04_voice/LINE-NNN/takeA1.wav` (next takes get the next number; nothing is overwritten)
- `04_voice/lines.csv` (line, selected take, duration in frames, hash)
- `04_voice/pronunciation_vNN.csv`
- `state/rights.csv` rows for voice consent (written by the coordinator)

## What to record in state

Through the coordinator, using `state_check.py write` — never by editing `state/` files directly from the hub:

- per line: take list, selected take, duration in frames, hash, lock status;
- the voice and the model name as read live, with date and interface;
- the paid request record of each generation (`intent_id`, estimate, result);
- voice consent as rights evidence: whose voice, what use is allowed (clone, change, synthetic speech), scope, date, expiry, where the document is. Never store the document's private content or any key in state or reports.

## Acceptance

No FilmGuard picture gate applies here; the line lock is this hub's gate, and it feeds Gate B of every clip that uses the line.

- The owner has listened to every line. Without it the line is UNVERIFIED, whatever the transcript says.
- The local transcript agrees with the line text.
- Duration in frames is recorded and fits the shot duration in the shot list (if not, report it; do not stretch audio here).
- File is clean: no clipping, no cut-off start or end, no leftover noise.
- Consent evidence exists in `state/rights.csv` for every cloned or changed voice.
- The agent that generated a take does not issue its PASS; the check comes from the transcript tool plus the owner.

## Owner decisions

- (1) Technical result: transcript and file checks, with evidence.
- (2) Artistic choice: the owner selects the take and locks the line.
- (3) Permission to send to an external service: needed to send text or audio to ElevenLabs (TTS, voice changer, isolator, cloud STT), even when free. Sending a real person's voice also needs that person's consent.
- (4) Permission to spend: one permission per generation, one take per permission.
- (5) Permission to publish: not used here.

One decision never implies another. A consent to synthesize is not a consent to clone; a permission to send is not a permission to spend.

## On FAIL / UNVERIFIED / BLOCKED

- FAIL: record the exact defect, fix the pronunciation sheet or the direction first, then ask for a new decision 4 for a new take. No automatic paid retry. A service outage is not a quality failure.
- UNVERIFIED: transcript done but not heard, or heard on a doubtful device. Wait for the owner; do not lock.
- BLOCKED: consent missing, permission missing, or local transcription unavailable. Name who must supply it.
- A request whose result is UNKNOWN blocks resubmission until the owner decides (`~/.claude/skills/cinatech-tool-state/references/paid-requests.md`).
- Changed line text or changed take after lock: STALE propagation per `~/.claude/skills/cinatech-tool-state/references/stale-table.md` (take, shot duration, animatic, subtitles, mix, lips of that range).
- Withdrawn or expired consent: every take bound to that rights row becomes STALE and publication is BLOCKED.

## N/A cases

- Silent film: the whole hub is N/A; record the reason.
- Strategy "the video model's own audio": only a guide voice is made here (for the animatic and timing); the final line lock happens after video generation.
- Human recording supplied by the owner: steps 3-4 are N/A; steps 1, 2, 5, 6 still apply.

## Next hub

`cinatech-05-previs`, entry `board` (the animatic uses the locked or guide takes).

## Cost and context

- Steps 1, 2, 5, 6 cost nothing. Each generation is paid: show an estimate first and follow `~/.claude/skills/cinatech-tool-state/references/paid-requests.md`.
- The reconciliation method for ElevenLabs requests is UNVERIFIED; treat a lost response as UNKNOWN, never resend on your own.
- Work line by line; load one line's row, not the whole script. Owner reports are Word only, in `گزارش‌ها`.

## گفتار در روش راهنمای حرکت (به‌روز ۲۰۲۶-۱۲-۲۴)
قدم ۶ [راهنمای حرکت Blender برای ساخت ویدیو](../shot-reconstruction/references/video-guide.md):
- فایل تأییدشدهٔ هر گفتار از همان آغاز روی تایم‌لاین Blender می‌نشیند و جای هر عبارت از خود فایل اندازه گرفته می‌شود (`../shot-reconstruction/scripts/lip_table.py voice`). زمان‌های متنِ مدل از همین اندازه‌ها رونویسی می‌شود.
- هر گفتار یک دستهٔ لب دارد: L0 (گوینده بیرون قاب، پشت به دوربین یا خیلی دور)، L1 (دهان کوچک است و هم‌زمانی قول داده نمی‌شود)، L2 (دهان خوانا: فقط یک گوینده در هر ساخت، و بعد همین صدای تأییدشده روی لب مدل می‌نشیند).
- دادن فایل صدا به مدل لب را قفل نمی‌کند؛ مدل جمله را دوباره می‌سازد و زمانش را عوض می‌کند.
- بازهٔ عبارت‌های هر گوینده به `tracks.json` می‌رود (`speech`) تا نقشهٔ حرکت بگوید کسی هنگام حرف از پشت سر او رد می‌شود یا نه.
- تنها تغییر مجاز روی گفتار قفل‌شده پس از برداشت: تنظیم سرعت هجاها با لب خود مدل، بی تغییر زیروبمی و کلمه، در فایل تازه و با پذیرش شنیداری مالک (`../shot-reconstruction/scripts/voice_fit.py`؛ آزموده روی B018 T08).
- گفتار قفل‌شده برای جاافتادن برش، افکت یا موسیقی جابه‌جا نمی‌شود. اگر برش وسط یک جمله افتاد و نمای بعد گوینده را نشان نمی‌دهد (برش به شنونده، مثل B018)، بخشِ بعد از برش L0 است؛ اگر برش به نمای خود گوینده است، آن بخش دستهٔ همان نما را می‌گیرد.
