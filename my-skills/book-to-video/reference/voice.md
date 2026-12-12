# Voice — ساخت گفتار فارسی

Engine comes from `00_settings.json → voice.engine`. Input for every engine: `audio/E01/lines.json` = `[{"id":"L01","text":"…","pause_after":0.4}]` (one entry per script line). Output for every engine: `audio/E01/lines/L01.wav…`, `narration.wav` (−16 LUFS), `timing.json`.

## moss-local (free, offline) — default
- Installed at `E:\AIModels\persian-tts` (venv `venv-moss`, model `nimaaaAI/MOSS-TTS-Nano-Persian`, cache `hf`). If missing, ask before downloading (about 1 GB plus torch).
- Run (Git Bash):
  ```
  export HF_HOME=E:/AIModels/persian-tts/hf PYTHONIOENCODING=utf-8
  E:/AIModels/persian-tts/venv-moss/Scripts/python.exe <skill>/scripts/tts_moss.py \
    --lines audio/E01/lines.json --out audio/E01 --ref audio/ref_voice.wav \
    --moss-repo E:/AIModels/persian-tts/MOSS-TTS-Nano --tries 3
  ```
- Reference voice: best is a clean 5–15 s Persian recording of the chosen narrator. Without one, test the bundled English refs on one line and keep the one with the lowest CER (2026-12-10 test: `assets/audio/en_2.wav` CER 0.105; others 0.23–0.26). An English reference gives a slight foreign accent.
- Measured pace with en_2: about 100 Persian words per minute. Budget the script with this number.
- Each line is checked with Whisper medium (CPU); CER > 0.12 → retried with another seed (up to `--tries`), best kept, flagged in the report. Regenerate single lines with `--only L04 L07`.

## edge-tts (free, cloud)
- Text is sent to Microsoft's online service: say so and get a yes. Voices to try: `fa-IR-FaridNeural` (male), `fa-IR-DilaraNeural` (female) — not yet tested on this machine.
- `pip install edge-tts`, one file per line: `edge-tts --voice fa-IR-FaridNeural --text "…" --write-media L01.mp3`, then the same trim/loudness/timing steps (reuse tts_moss.py functions or ffmpeg).

## elevenlabs (paid)
- Use the ElevenLabs connector or `elevenlabs-text-to-speech` skill. Before generating, show total characters and the estimated credits; generate only after a clear yes; no automatic retries. Model with Persian support (v3 or a newer one that lists it; multilingual v2 does not list Persian, check the model list first); add a pronunciation dictionary for terms.

## user-recording
- The user reads `02_script_E01.md` line by line (one file per line ID, or one long file). For one long file, cut by silence and align with Whisper timestamps.

## Common checks
- Loudness −16 LUFS integrated, true peak ≤ −1.5 dBTP.
- Pauses: 0.4 s default, 0.6 s after a question or a section end, 1.2–1.5 s before the outro.
- Always attach one sample for the user to listen to (Gate G4). Claude cannot hear audio: report CER and loudness, mark listening quality UNVERIFIED.
