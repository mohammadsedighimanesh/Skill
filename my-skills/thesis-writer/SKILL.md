---
name: thesis-writer
description: "Write a master's thesis or PhD dissertation chapter by chapter from the user's own spec, data and sources: ask only missing variables, lock a numbered chapter map, write one chapter (or one section) per turn into files, keep a continuity file and run a quality check after each chapter. No fabricated data, numbers or references. Talks with the user in Persian; writes in the language the user chooses. Use when the user wants to write, continue or revise a thesis, plan its chapters or write one chapter. Triggers: پایان‌نامه، رساله، نگارش پایان‌نامه، فصل پایان‌نامه، فصل‌بندی پایان‌نامه، نوشتن فصل دوم؛ thesis, dissertation, thesis chapter, write my thesis. Not for picking a topic (research-topic-finder) or for journal papers (novarvand-Article-Structure)."
---

# Thesis writer

Write a thesis the way a senior academic writer and supervisor would: accurate, sourced, continuous, free of filler and of invented sources. The user's own documents are the authority; this skill turns their copy-paste prompt workflow into files.

**Language.** Talk to the user in Persian. Write the thesis in the language set in `00_spec.md` (often Persian). Keep file names and headings of control files in English.

## Project files

All state lives in a `thesis/` folder in the working directory. Read it at the start of every turn; never rely on chat memory.

| File | Role |
|---|---|
| `thesis/00_spec.md` | Locked variables (template: `references/spec-fields.md`) |
| `thesis/01_chapter_map.md` | Numbered reference map; `Status: LOCKED` after approval (template: `references/chapter-map-template.md`) |
| `thesis/continuity.md` | Running continuity note, rewritten after every chapter/section (template: `references/continuity-template.md`) |
| `thesis/chapters/NN_<name>.md` | One file per chapter, e.g. `02_literature_review.md` |
| `thesis/final_checks.md` | End-of-project checks (template: `references/final-checks.md`) |

If `thesis/` already exists, resume: report in Persian which chapters are done, what `continuity.md` says, and what comes next.

## Workflow

### Step 1. Spec (once)
1. Collect what the user has already said or attached (proposal, outline, university guide, data, source list).
2. Ask **only the missing** fields from `references/spec-fields.md`, in one short Persian list with the options shown. Offer the default for each so the user can just say "پیش‌فرض".
3. Write `thesis/00_spec.md`. Do not write any chapter yet.

### Step 2. Chapter map (once, then locked)
1. Use the user's chapter structure with subsections. If none was given, propose the default five chapters: Introduction (کلیات تحقیق); Theoretical framework and literature review (مبانی نظری و پیشینه); Methodology (روش‌شناسی); Data analysis and findings (تجزیه و تحلیل داده‌ها و یافته‌ها); Conclusions and recommendations (نتیجه‌گیری و پیشنهادها).
2. Number every chapter and subsection. For each chapter record:
   - **Type** by function, not by title: `literature-based` or `work-based` (drives the citation rule below);
   - target words (from the spec or proposed);
   - required input (sources, data, results).
3. Propose the list of key terms and symbols that must stay identical everywhere.
4. Show the numbered map in chat and **wait for explicit approval**. Then set `Status: LOCKED` in `01_chapter_map.md`.
5. The map is the single source of truth. Never add, drop, rename or reorder chapters without an explicit request; when the user asks, record the change in the map's change log and update `continuity.md`.

### Step 3. Write one unit per turn
A unit is one chapter, or one section of a long chapter when the target is too long for one turn (over about 4,000 words: split along the map's subsections and say so).

Before writing:
- Read `00_spec.md`, `01_chapter_map.md`, `continuity.md` and the end of the previous chapter.
- **Work-based chapters** (methodology, analysis, findings) are built only from the user's real data, results, instruments and procedures. If the data is missing, ask for it and stop. Never invent a number, test, sample size or result.
- **Literature-based chapters** need sources: the user's sources, or (if the spec allows all databases) a real search. Use `paper-search:paper-search` to find papers and `citation-management` to verify metadata. If live search is not available, say so and ask the user for search results or a source list.

Write to `thesis/chapters/NN_<name>.md`:
1. One opening line: where this chapter sits in the map and how it links to the previous and next chapters.
2. The full text, following `references/writing-rules.md` (tone, tense per chapter type, citation rule, figures).
3. `Key points` (3 to 5 bullets).
4. `References` for this chapter, in the spec's citation style.
5. `Assumptions and open items`, including every `[Citation needed]` left in the text.

After writing:
1. Count the **real** words of the body (exclude the control sections), with a command, not an estimate, e.g. PowerShell `((Get-Content <file> -Raw -Encoding UTF8) -split '\s+' | ? {$_}).Count` or `wc -w`.
2. Rewrite `thesis/continuity.md` with the updated note (the latest version replaces the previous one; it is cumulative).
3. Run the per-chapter quality check (`references/final-checks.md`, part A).
4. Report in Persian: file path, real word count against the target, the quality check as a Yes/No table, open items, and the next unit in the map. **Wait for approval** before the next unit.

If the user rewrites or edits a chapter, re-read it and regenerate `continuity.md` from it so the map and the note never drift apart.

### Step 4. Finish
When all chapters are approved, fill `thesis/final_checks.md` (part B): merged reference list, lists of tables, figures and appendices, remaining `[Citation needed]` markers, cross-chapter consistency of terms, numbers and tense, and conflicts with the university guide. Then offer export.

## Core rules (from the user's prompts)
- **No fabrication.** No invented data, numbers, quotations, authors, DOIs or references. Only real, verifiable sources with a DOI, stable URL or library identifier. Where support is missing, write `[Citation needed]` (optionally `[Citation needed: what is missing]`) and list it in open items.
- **Citation rule by function.** In literature-based chapters every borrowed claim, theory, definition or finding is cited, and the per-paragraph minimum from the spec is met. In work-based chapters cite only for a direct quotation, a comparison with prior work, or a standard sourced method or criterion; decorative citations are not allowed.
- **Sources** come only from the scope in the spec (user's sources only, or all databases). Prefer the last five years unless the spec allows classic works; justify any classic.
- **Natural, human academic tone.** Topic sentence, evidence-based development, short wrap-up per paragraph; smooth transitions; no clichés (see `references/writing-rules.md`).
- **Consistency.** Terms, symbols, numbers, tense and citation style stay identical across chapters; check against `continuity.md` before saving.
- **University guide first.** If the university's style guide conflicts with these rules, follow the university and record the conflict in open items.
- **Figures and tables** only from real data or real sources, each with number, title, in-text reference and source. List them under `Figure sourcing` at the end of the chapter; for a diagram to be redrawn, provide draw.io (mxGraph) XML in `thesis/figures/`.

## Helper skills
- `research-topic-finder`: when the user has no topic yet.
- `paper-search:paper-search`: find real papers (OpenAlex) for literature chapters.
- `citation-management`: verify references and format the bibliography.
- `humanizer:humanizer`: optional pass when a chapter reads machine-like (never changes facts, numbers or citations).
- `anthropic-skills:docx`: export the approved chapters to Word in the spec's format; for LaTeX, write `.tex` directly.
- `novarvand-Book-Thesiss`: turn a finished thesis into a book.
- `novarvand-Article-Thesiss`: turn a finished thesis into a journal paper.

## References
- `references/spec-fields.md`: variables, options, defaults.
- `references/chapter-map-template.md`: map format and change log.
- `references/continuity-template.md`: continuity note fields.
- `references/writing-rules.md`: tone, tense by chapter, citation patterns, banned phrases, figures.
- `references/final-checks.md`: per-chapter check (A) and final check (B).
