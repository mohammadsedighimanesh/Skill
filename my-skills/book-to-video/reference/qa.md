# QA — چک‌لیست کیفیت هر قسمت

Write `render/qa_E01.md` with PASS / FAIL / UNVERIFIED for each item and the evidence (frame time, file, number).

1. Coverage: every concept of the episode is said AND shown (table from the concept map, with shot IDs and times).
2. Facts: numbers, names and definitions match the book (page refs).
3. Script ↔ audio: Whisper transcript per line, WER ≤ 0.25; list worse lines.
4. Audio: integrated loudness −16 ±1 LUFS, true peak ≤ −1 dBTP, no clicks, pauses between ideas 0.3–0.6 s.
5. Sync: each element appears within ±0.3 s of being said (check 5 random moments).
6. Subtitles (if on): size and position per settings, ≤ 2 lines, never covers content, timing matches speech, correct ZWNJ, RTL punctuation.
7. Text on screen: spelling, Persian digits, no clipped or overflowing text, readable contrast (≥ 4.5:1).
8. Visual: one hero per shot, nothing static > 3 s, palette consistent with the bible, no stray English/Chinese template text.
9. Contact sheet: frames every 2 s reviewed by eye (Claude looks at the images).
10. Things not checked (for example the listening quality of the voice) are marked UNVERIFIED and named in the report.
