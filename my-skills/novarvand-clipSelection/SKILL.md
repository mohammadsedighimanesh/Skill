---
name: novarvand-clipSelection
description: "نوآروند، انتخاب بخش‌ها از چند نسخهٔ یک آهنگ (یا گفتار): مقایسهٔ دو یا چند تیک Suno/ElevenLabs، جدا کردن بخش‌ها با متن ترانه، ساختن فرم شنیداری A/B برای انتخاب صاحب کار، و سرهم کردن نسخهٔ ترکیبی روی ضرب (هم‌تمپو با rubberband، جداسازی آواز با demucs، برش در سکوتِ آواز، کراس‌فید، جابه‌جایی یک خط). Triggers: انتخاب بخش، فرم انتخاب، دو نسخه آهنگ، ترکیب دو نسخه، این بخش از این نسخه، بهترین تیک، سرهم کردن آهنگ، نوآروند کلیپ؛ compare takes, A/B form, comp takes, splice two Suno versions, pick best sections. Not for writing lyrics (music-studio) or editing video (edit-studio)."
---

# Novarvand - Clip Selection (انتخاب بخش‌ها از چند نسخه)

Goal: the owner listens section by section, picks the better take for each section (or one line from the other take), and gets one song built from the choices, on the beat, without touching the original files.

Show first (Persian, one line): «نوآروند، انتخاب بخش‌ها: ۱) بررسی نسخه‌ها ← ۲) فرم شنیداری ← ۳) جواب صاحب کار ← ۴) ساخت نسخهٔ ترکیبی ← ۵) فرم بررسی محل اتصال‌ها»

Everything here is local and free (ffmpeg, librosa, faster-whisper, demucs). Nothing is uploaded. Reply in plain Persian. Never overwrite: new files get `_v00N`.

Scripts are in this skill's `scripts/` folder; the form template is `templates/form.html`. Work files go in the session scratchpad (`mix/`); deliverables go in the project folder.

## Step 1 - Check the takes (report numbers, not guesses)
1. Decode every take to `48 kHz stereo float WAV` with ffmpeg (originals are only read). Prefer a WAV download of each take; an mp3 take is fine for choosing, but say that the final quality follows the source.
2. Run `python scripts/analyze.py A.wav B.wav …` (in `mix/`): length, loudness (ebur128), exact tempo (comb search over the onset envelope, several windows, so slow drift shows) and key (chroma correlation). Same key = can splice. Tempo difference above ~1% = stretch the other takes to the master's tempo before splicing (Step 4).
3. Transcribe each take with faster-whisper `small` (16 kHz mono numpy input, `language` set) only to find where each lyric line sits. Whisper on a sung mix is NOT reliable for pronunciation: the owner's ear decides. Do use it to spot obvious word swaps (e.g. «بدتر» sung where the lyrics say «بهتر») and list them as "به این دقت کنید".
4. Split the song by the lyrics file (verse/chorus labels) into 8–16 sections that make sense to the owner (a scene, a chorus, the intro…). Write a table: section id, title, start–end in every take.

## Step 2 - Listening form (the owner must be able to tell "what is where")
Write `sections.json` (format in `scripts/make_form.py`) and run:
`python scripts/make_form.py sections.json "<project>/مقایسهٔ نسخه‌ها"`
Each section shows: number, a short Persian title, times in every take, the exact lyrics of that piece, one "به این دقت کنید" hint (a hard word, a voice that must stay male, a known whisper warning), one player per take, a choice (A / B / … / فرقی نمی‌کند) and a note field. The buttons «ساختن متن جواب» and «کپی» build the reply text.
- Test it before handing over: in the Claude Browser pane a `file://` page cannot play relative audio (media error 4). Serve the folder with `python -m http.server 8765 --bind 127.0.0.1` from inside that folder (background), open `http://127.0.0.1:8765/<form>.html`, check every `<audio>` loads (readyState / duration), then tell the owner. Stop the server when the work is done.
- Tell the owner: listen, choose, write a note if one line of the other take is better, press «ساختن متن جواب», copy, send.

## Step 3 - Read the reply
The reply lists `NN title: A|B — note`. Turn it into a plan: runs of the same take become one segment; a note like «این خط در B بهتر است» becomes a line swap (two extra joins). A note about voice, gender or a wrong word that NEITHER take has right cannot be fixed by splicing: say so plainly and offer the real fix (Suno "Replace section" / a new take, ElevenLabs for a spoken line), with cost, and continue with the rest.

## Step 4 - Build the combined song
1. Master take = the take used most (or the WAV one). Stretch every other take to the master tempo, pitch unchanged:
   `ffmpeg -i B48.wav -af "rubberband=tempo=<pB/pA>:pitchq=quality:formant=preserved:transients=crisp:channels=together" -c:a pcm_f32le Bs48.wav`
   (tempo = other beat period / master beat period, so `>1` speeds up a slower take).
2. Separate vocals of each take: `python -m demucs --two-stems vocals -n htdemucs -o sep A48.wav B48.wav` (CPU, about 2–4 min per song; needs `torch` CPU + `demucs`, install with pip once if missing).
3. Align the takes: `python scripts/align.py A48.wav Bs48.wav` → DTW map (`wp.npy`) on chroma + MFCC, and beat lists.
4. For every join write a search window in master time in `joins.json` and run `python scripts/cuts.py`: it picks a beat where BOTH vocal stems are quiet, maps it to the other take with DTW, snaps to its beat and refines by cross-correlating the accompaniment onsets. Check every chosen cut: vocal level of both takes low (< ~0.1 of the loud level), correlation high. For a line swap the window is the short gap between two sung phrases; if no quiet beat exists, say so and keep the section whole.
5. Write `plan.json` (segments in each take's own time) and run `python scripts/splice.py plan.json "<project>/<song> - ترکیبی v001.wav"` (40 ms equal-power crossfades, per-take gain to match loudness, 24-bit). Also export an mp3 (320k) next to it.
6. Measure: ebur128 of the result vs the takes, true peak < -1 dBTP, length, and the list of join times. Final mastering to the delivery loudness is a later step (export), not here.

## Step 5 - Check the joins with the owner
Make a second small form (same template): one clip per join, 6 s before to 6 s after, with what was joined ("B → A، شروع بخش حقوق"). The owner says OK or which join sounds wrong. Fix only that join (another beat, longer crossfade, or keep one take for the whole section) and make `v002`. Never claim a join is inaudible: only the owner's ear can pass it.

## Report and history
Final Persian report (درخواست / کارهای انجام‌شده / نتیجه و کیفیت / مشکلات و راه‌حل‌ها / کارهای باقی‌مانده / گام بعدی پیشنهادی) saved as Word in the project's `گزارش‌ها`, plus one entry in `گزارش‌ها/پرونده_پروژه.md`. List: which take each section came from, every join time, line swaps, what could not be fixed by splicing, measured loudness.
