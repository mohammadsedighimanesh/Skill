---
name: novarvand-Thesis-Writing
description: "نوآروند، پایان‌نامه، گام ۳ از ۳: نگارش فصل‌به‌فصل پایان‌نامه یا رساله با لحن انتخابی و منبع واقعی. Asks first for language, tone and voice (the owner's own writing, sample theses of the same university, or neutral academic), person (پژوهشگر/impersonal or we), citation style and sources; then writes one chapter or section per turn on the locked chapter map, with tense and citation rules by chapter function, a continuity file, evidence and DOI checks by script, real word counts and a quality check per chapter, and finally merges everything into a Word file. Never invents data, numbers or references. Triggers: نوآروند نگارش پایان‌نامه، نوشتن فصل پایان‌نامه، نگارش رساله، فصل دوم پایان‌نامه، لحن پایان‌نامه، ویرایش پایان‌نامه؛ write thesis chapter, dissertation writing, thesis editing."
---

# Novarvand - Thesis - Writing

Writes the thesis the way a careful senior academic and supervisor would: accurate, sourced, continuous, in a consistent tone. Talk to the owner in Persian; write the thesis in the language of `thesis/00_spec.md`. Read `thesis/` at the start of every turn. If `thesis/01_chapter_map.md` is missing or not `LOCKED`, open `novarvand-Thesis-Structure` first.

## Show first (Persian, one line)
«نوآروند، پایان‌نامه، گام ۳ از ۳: نگارش | ساختار: `novarvand-Thesis-Structure` | فصل فعلی: <شماره و نام>»

## Step 1 - Tone and voice (once; one message with defaults)
1. **Voice source:** the owner's own earlier writing (best) | 2-3 approved theses of the same university and field | neutral academic (default).
2. **Person:** impersonal / «پژوهشگر» (default for Persian theses) | «ما» | «نگارنده». One choice for the whole thesis.
3. **Formality:** formal academic (default) | formal but plainer (for applied fields).
4. **Terms:** Persian equivalents with Latin on first use (default) | Latin kept.
5. **Citations:** style from the spec; per-paragraph minimum in literature chapters (default 1).
6. **Sources:** the owner's files | search with permission | both.
Read the samples in full and write `thesis/voice_card.md` as in [references/prose.md](references/prose.md): how sections open, sentence length, verbs for claims, connectives, hedging. Learn habits; never copy sentences. Show the card; the owner approves it.

## Step 2 - One unit per turn
A unit is one chapter, or one section when the chapter target is over about 4,000 words.
Before writing: read `00_spec.md`, `01_chapter_map.md`, `continuity.md`, `voice_card.md` and the end of the previous unit.
- **Work-based** (method, findings, implementation): only the owner's real data, results, instruments and procedures. Missing: ask and stop. Never invent a number, test, sample size or result.
- **Literature-based** (introduction, theory, literature review): sources before sentences, as in [references/sources.md](references/sources.md): fill `thesis/evidence.csv` with the exact passage behind each borrowed statement; no passage, no sentence. Search only with permission (`paper-search:paper-search`, `citation-management`, `literature-review`). Gaps are `[Citation needed]`, never filled from memory.
- Tense, tone and citation rule by chapter function: [references/writing-rules.md](references/writing-rules.md). Literature review is critical and grouped by theme, not a list of summaries; it ends with the gap that this thesis fills.

Write `thesis/chapters/NN_<name>.md`: one opening line on where the chapter sits; the text; `Key points`; `References`; `Assumptions and open items`.
For the prose open **one** language skill: Persian `persian-writing` (`references/academic.md`); English `academic-humanizer`, then `sciwrite` for editing.

## Step 3 - Check the unit
Paths are relative to this skill's folder.
```
python scripts/check_style.py --text thesis/chapters --keep thesis/terms.txt --report thesis/style_check.md
python scripts/check_evidence.py --evidence thesis/evidence.csv --sources thesis/sources --report thesis/evidence_check.md
python scripts/check_refs.py --refs thesis/references.md --text thesis/chapters --report thesis/ref_check.md
```
- Fix stock wording by saying the specific thing, not by swapping synonyms. Terms in `terms.txt` stay identical.
- Every evidence row `FOUND`, then read each pair yourself: does the passage support the sentence at this strength?
- References: correct or remove `NOT FOUND`, `WRONG DOI`, `RETRACTED`; never report `UNCHECKED` as checked.
- Count real words with a command, not an estimate.
- Run the per-chapter check (A) of [references/final-checks.md](references/final-checks.md).
- Rewrite `thesis/continuity.md` ([references/continuity-template.md](references/continuity-template.md)).

## Step 4 - Report and wait
Persian: file path, real words against target, the check as a Yes/No table, evidence and references found / missing, open items, the next unit. Wait for approval before the next unit. If the owner edits a chapter, re-read it and regenerate `continuity.md`.

## Step 5 - Finish
When all chapters are approved: part B of `final-checks.md` (merged references, lists of tables and figures, remaining `[Citation needed]`, consistency of terms, numbers and tense, conflicts with the university guide), Persian and English abstracts written last from the approved text, then one Word file in the university's format (`anthropic-skills:docx`; LaTeX on request).

## Honest limits
- The aim is good specialist prose, not a promise about AI-detector scores and not a way to hide AI use. If the university asks for an AI-use statement, prepare it in `thesis/disclosure.md`.
- The student must read, understand and own every sentence and must be able to defend it.
- Data, results and methods come only from the owner.
