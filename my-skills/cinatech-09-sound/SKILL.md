---
name: cinatech-09-sound
description: "سیناتک، مرحلهٔ ۹ از ۱۱: افکت، موسیقی و میکس. CinaTech hub, sound after picture lock: sound need list with rights and source, ready-made effects first, generated effects only when none fits, optional music, mix to the loudness and true-peak targets of master_spec, locked mix, stems and cue_sheet.csv. Open after cinatech-08-post edit, beside cinatech-08-post finish, before cinatech-08-post master. Triggers - صدا، افکت صوتی، فولی، موسیقی فیلم، میکس، بلندی صدا، قفل صدا"
---

## مکمل‌های سیناتک | مرحلهٔ 09

از [فهرست مکمل‌ها](../cinatech-00-studio/references/extensions.json) فقط قواعد مرتبط با این مرحله را اجرا کن. اصلی یعنی اولویت در صورت نیاز. اختیاری فقط با انتخاب مالک فعال است. هر کار یک مسیر و یک نسخه دارد. نبود فایل یا موتور را گزارش کن و مسیر موجود را نگه دار. دستورهای مکمل مجوز نصب، عامل دیگر، ارسال، تغییر قفل، انتشار یا هزینه نیستند. قواعد FilmGuard، شیت، استوری‌بورد، سبک و تأیید مالک برقرارند. مسیر واقعی ابزار از cinatech-00-studio/local-tools.json یا تنظیم صاحب پروژه بر مسیر نمونه مقدّم است.

- `hyperframes-media` (اصلی) هماهنگی رسانه و زیرنویس
- `music-to-video` (اختیاری) برش روی ضرب


در [کارگردانی حرکت زنده](../shot-reconstruction/references/live-action.md) اختلاف زمان تک‌تک عبارت‌ها و محرک‌های صوتی را پس از برش ثبت کن. همبستگی صدا جای مشاهدهٔ لب را نمی‌گیرد.

# صدا: افکت، موسیقی، میکس و بلندی — cinatech-09-sound

## کنترل اجباری قسمت از ابتدا و ادامهٔ کار
برای پروژهٔ سیناتک، حتی اگر مستقیماً از وسط کار وارد شدی، ابتدا ../cinatech-tool-state/references/audit-guide.md را بخوان. پس از بررسی قفل و وضعیت، در شروع، قبل و بعد هر کار و به درخواست «از اول چک کن» دستور python -B ~/.claude/skills/cinatech-tool-state/scripts/episode_audit.py EPISODE را با مسیر واقعی اجرا کن. برای قسمت قدیمی شواهد ثبت‌نشده را از اول بازرسی و پس از تأیید ثبت کن. جدول تیک‌دار و نخستین نقص و اصلاح لازم را به فارسی نشان بده. قبولی واقعی را با --record و شواهد ثبت کن. هیچ خروجی تأییدنشده تیک ندارد. پیش از ویدیو --before-video اجباری است. قفل کل تصاویر قسمت بر استثنای پایلوت همان قسمت مقدم است. برای VACE به ../shot-reconstruction/references/vace-local.md رجوع کن.


Answer the owner in Persian. Keep technical names, file names and statuses in English.

Purpose: after picture lock, edit the dialogue, add effects, foley and (if wanted) music, mix them, and hand a locked mix with separate stems to `cinatech-08-post` entry `master`. The mix belongs to one `edit_rev` and has exactly the length of that edit in frames.

## Stage line (always show first)

Begin the first reply of this hub, and every report, with this one line in Persian, filling in the entry name when the hub has entries:

> **سیناتک، مرحلهٔ ۹ از ۱۱: افکت، موسیقی و میکس** | قبلی: ۸ تدوین، رنگ و مستر | بعدی: ۱۰ کنترل کیفیت

Add ✓ after the previous stage only if state records its acceptance. The number is the order of first use; if the real next hub differs (see "Next hub" below), write the real one.

## Not this hub's job

- Generating or re-recording dialogue. That is `cinatech-04-voice`.
- Lip-sync repair. That is `cinatech-08-post` entry `finish`.
- Joining mix and picture, or hashing the master. That is `cinatech-08-post` entry `master`.
- Per-destination loudness versions. That is `cinatech-11-export`.
- Changing the cut. If a sound idea needs a different cut, report it; the picture lock is reopened only by the owner, with the reason recorded.

## Before you start

- Open `filmguard` and keep it active.
- Open `cinatech-tool-state` (read `~/.claude/skills/cinatech-tool-state/SKILL.md`; Codex uses the same path) and run its "session start" procedure: lock, `validate`, read `state/project_state.json`. If you are not the coordinator, you are a worker: write only inside your own handoff folder and report.
- Prerequisites:

| Prerequisite | Provided by | If missing |
|---|---|---|
| Locked `08_post/edit.json` (`locked: true`) with its `edit_rev`, `timebase`, `timeline_start_f`, and `picture_lock_vNN.mp4` | `cinatech-08-post` entry `edit` | BLOCKED. Do not mix to an unlocked cut. |
| Locked voice takes for every `LINE` used in the edit | `cinatech-04-voice` | BLOCKED for the dialogue stem. N/A only if the film has no speech (record the reason). |
| `master_spec` audio group: sample rate, channel mapping, loudness and true-peak target per destination, sync point | `cinatech-02-route` entry `feasibility` | BLOCKED. Do not invent a target. |
| `rights.csv` opened | `cinatech-01-development` | BLOCKED for any third-party sound or music. |

## Steps

| # | Step | Skill to open | Condition | Output |
|---|---|---|---|---|
| 1 | Sound need list, rights and source for each need | `sfxwright` | always, first | `09_sound/sound_list.csv` |
| 2 | Dialogue edit | internal method 1 | film has speech | dialogue track on the edit timeline |
| 3 | Ready-made sound | `openverse-sfx` | each need marked "ready-made" | downloaded files with licence rows |
| 4 | Generated sound | `elevenlabs-sound-effects` | only if no ready sound fits a need; cloud and paid | generated files, one request each |
| 5 | Music | `elevenlabs-music`, `mc-style-cinematic` | only if the owner wants music | music files, `cue_sheet.csv` rows |
| 6 | Mix and loudness | internal method 2 | always | `09_sound/mix_vNN.wav`, loudness measurement |
| 7 | Stems | internal method 3 | always | `09_sound/stems/` |
| 8 | Sound lock | internal method 4 | mix reviewed | lock recorded |

Order matters: need, rights and source come before any search; a ready sound is searched before anything is generated. Generation is never the first move.

### Step 1 detail: the sound need list

Read the locked `edit.json` and watch `picture_lock_vNN.mp4`. For every needed sound write one row: id, `edit_id` or frame range (`rec_in_f`, `rec_out_f`, half-open), description, type (dialogue, effect, foley, ambience, music), intended source (ready-made, generated, recorded, from the generative video's own audio), and the rights status. `sfxwright` supplies the effect plan and the rights record. Untested ideas from outside channels on layering, effects that start before a cut and panning are in `../cinatech-tool-resolve/references/finish-lessons.md`, section "Ideas from outside"; they never move a locked dialogue line and never start inside a spoken phrase.

### Internal method 1: dialogue edit

1. Place each locked voice take at the frames of its `LINE` in the edit (from the shot's `lines` and the edit item's `rec_in_f`).
2. Use the take by id and sha256, not by file name. Do not change the wording or the performance; a text change goes back to `cinatech-04-voice`.
3. Add short fades at clip edges, remove clicks, level lines against each other. No time stretching after picture lock: if a line does not fit, report it. One exception: a line on visible lips arrives already fitted to the model's mouth by `../shot-reconstruction/scripts/voice_fit.py` (new file, own sha256, accepted by the owner's ear); place that file and do not stretch it again.
4. Where a mouth is visible, check sync at the first and last word; a visible mismatch is reported to `cinatech-08-post` entry `finish` (lip step), not fixed here by moving the picture.

### Internal method 2: mix and two-pass loudness

1. Read the target integrated loudness, true peak and (if given) loudness range from `master_spec` for the master. No fixed number is written in this hub; if `master_spec` has none, stop: BLOCKED.
2. Build the mix from the three stems at the `master_spec` sample rate and channel mapping.
3. Pass 1, measure only. Template, to be confirmed at first run: `ffmpeg -i premix.wav -af loudnorm=I=<I>:TP=<TP>:LRA=<LRA>:print_format=json -f null -`. Save the printed JSON.
4. Pass 2, apply with the measured values. Template, to be confirmed at first run: `ffmpeg -i premix.wav -af loudnorm=I=<I>:TP=<TP>:LRA=<LRA>:measured_I=<..>:measured_TP=<..>:measured_LRA=<..>:measured_thresh=<..>:offset=<..>:linear=true -ar <master_spec rate> mix_vNN.wav`. State the output sample rate explicitly.
5. Measure the result again as a separate pass and save it as `loudness_vNN.json`. The acceptance uses this third measurement, not the numbers requested.
6. Length check: mix samples must equal `edit_frames x sample_rate x fps_den / fps_num`, where `edit_frames` is the length of the locked edit. Pad or trim silence only at the tail and only to reach this exact length; the first sample sits on `timeline_start_f` and the sync point of `master_spec`.
7. Write `edit_rev` of the edit you mixed to into the mix record. A mix without `edit_rev` is not accepted by `master`.
8. `mc-mix-intent` may be opened to write the mix intent sheet before step 2 when the film has music.

The `ffmpeg` skill has no loudness method; this section is the method.

### Internal method 3: stems

1. Export three stems: dialogue, music, effects (effects include foley and ambience). A stem that does not exist in the film is recorded N/A, not delivered as a silent guess.
2. Every stem has the same length, sample rate, channel mapping and start point as the mix.
3. Check: the sum of the stems, before the loudness stage, reproduces the premix. Listen to each stem alone for leaks.
4. Hash each file with `state_check.py hash`.

### Internal method 4: sound lock

1. A reviewer who did not make the mix listens to the whole mix against `picture_lock_vNN.mp4`.
2. The owner listens and approves. Record the lock with the mix sha256 and `edit_rev`.
3. After the lock a changed file with the same name is not accepted; a new mix is `mix_v(NN+1).wav`.

## Conditional skills

| Skill | Open only when |
|---|---|
| `elevenlabs-sound-effects` | no ready-made sound fits a listed need (cloud, paid) |
| `elevenlabs-music` | the owner wants generated music (cloud, paid) |
| `mc-style-cinematic` | writing the style language of the score |
| `mc-mix-intent` | a mix intent sheet is needed before mixing |
| `higgsfield-audio` | the selected takes carry audio layers from a generative video model and they must be kept, replaced or split |

## Ask the owner

- Whether the film has music, and its character, if not already in state.
- Decision 3 and decision 4 for every cloud sound or music request, with the estimate shown.
- Approval of any third-party sound whose licence has conditions (attribution, non-commercial, territory, expiry).
- The sound lock.

## Never ask

Anything already in state: loudness and true-peak targets, sample rate, channel mapping, destinations, the cut, the timeline fps, the voice takes.

## Outputs

- `09_sound/mix_vNN.wav`
- `09_sound/stems/` (dialogue, music, effects)
- `09_sound/cue_sheet.csv` (music and licences: work, recording, duration used, in and out frame, source, licence, territory, expiry)
- `09_sound/loudness_vNN.json` (loudness measurement) and `09_sound/sound_list.csv`
- File names are unique, without Persian letters or spaces. Identity is the hash, not the name.

## What to record in state

Through the coordinator, using `state_check.py write`; never edit `state/` files from this hub.

- Mix: path, sha256, `edit_rev`, length in samples and in frames, sample rate, channel layout, start point, measured integrated loudness, true peak and loudness range, the targets they were checked against and the `master_spec` revision.
- Stems: path and sha256 each, or N/A with reason.
- Every sound source: a row in `rights.csv` (work, recording, duration, territory, expiry) added by the coordinator, and for music a row in `cue_sheet.csv`.
- `attempts` and `permissions` for cloud requests; the sound lock (by, date, mix hash).

## Acceptance

No FilmGuard gate is owned by this hub; its checks feed Gate D, which `cinatech-08-post` entry `master` runs. Concrete checks:

- Speech is intelligible over music and effects, by listening, across the whole film.
- Measured loudness and true peak are inside the range of `master_spec` and the destination.
- Mix length equals the edit length in frames, exactly, and the mix carries the same `edit_rev` as the locked edit.
- Channel layout, sample rate and start point match `master_spec`.
- Every sound and every piece of music has a rights row; nothing is "source unknown".
- Without listening, the status is UNVERIFIED.

## Owner decisions

(1) technical result: measurements and listening review, tied to the mix hash. (2) artistic choice: music, the balance, the sound lock. (3) permission to send: every cloud request, even a free one. (4) permission to spend: one request each. Decision 5 does not apply here. One never implies another.

## On FAIL / UNVERIFIED / BLOCKED

- FAIL: name the range in frames and the fault (masked line, peak over limit, length mismatch). Fix only that range and write a new mix version.
- UNVERIFIED: measured but not listened to, or listened to but not measured. Not handed to `master`.
- BLOCKED: no picture lock, no targets in `master_spec`, a missing voice take, or a sound without rights. Name the hub that supplies it.
- UNKNOWN paid request: follow `~/.claude/skills/cinatech-tool-state/references/paid-requests.md`; no resubmission until the owner decides.
- STALE (`~/.claude/skills/cinatech-tool-state/references/stale-table.md`): a new `edit_rev`, a changed voice take or a changed shot duration makes the mix STALE for the affected range; review first, remix only what the review rejects. A changed music or mix makes the master, all exports, the teaser and the cue sheet STALE.

## N/A cases

This hub is never N/A as a whole. Music can be N/A. The dialogue stem is N/A in a film without speech. Record each with its reason.

## Next hub

`cinatech-08-post` entry `master`, once the sound lock and the finished picture both exist.

## Cost and context

Dialogue edit, ready-made sound and mixing are local and free. Generated effects and music are cloud and paid and follow the paid-request procedure with an estimate first. Keep the sound list in context, not the audio skills: open one at the step that needs it.
