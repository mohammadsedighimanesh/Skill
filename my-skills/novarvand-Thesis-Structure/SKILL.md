---
name: novarvand-Thesis-Structure
description: "نوآروند، پایان‌نامه، گام ۲ از ۳: ساختار و فصل‌بندی پایان‌نامه یا رساله. Shows a complete chapter structure for the research type and field (quantitative, qualitative, mixed, engineering and lab, computer science and AI, medical and clinical, humanities and law, systematic review, PhD by publication), with front matter, subsections and word targets; lets the owner add, remove or change any part, checks it against the university guide, then locks the spec and the numbered chapter map in thesis/. Triggers: نوآروند ساختار پایان‌نامه، فصل‌بندی پایان‌نامه، ساختار رساله، سرفصل پایان‌نامه، فهرست مطالب پایان‌نامه؛ thesis structure, thesis outline, dissertation chapters."
---

# Novarvand - Thesis - Structure

Decides what the thesis contains and in what order, before a single paragraph is written. Talk to the owner in Persian. All state lives in `thesis/` in the project folder; read it first and never rely on chat memory. If `thesis/` exists, say which steps are done and continue.

## Show first (Persian, one line)
«نوآروند، پایان‌نامه، گام ۲ از ۳: ساختار | قبلی: `novarvand-Thesis-TopicSearch` | بعدی: `novarvand-Thesis-Writing`»

## Step 1 - Spec (ask only what is missing, one message, defaults offered)
Read `topics/03_proposals.md` if it exists. Fields and defaults: [references/spec-fields.md](references/spec-fields.md) (topic, field, degree, university and its guide, language, citation style, source scope, ethics, questions or hypotheses, length, output Word | LaTeX). Ask for the university's style guide file (شیوه‌نامهٔ نگارش): it decides fonts, margins, numbering and chapter names. Write `thesis/00_spec.md`.

## Step 2 - Show the structure
1. Pick the structure for the research type from [references/structures.md](references/structures.md) (S1–S9). If the type is unclear, show the two closest side by side and let the owner choose.
2. Show it **complete**: front matter, every chapter with its subsections, the function of each chapter (literature-based or work-based), the word target and the input it needs (sources, data, results).
3. Say plainly which parts depend on data the owner has not yet given.
4. The owner may add, remove, rename, merge or reorder anything. Show the whole table again after each change.

## Step 3 - Check and lock
1. Check against the university guide: number and names of chapters, abstract length, citation style, required parts (e.g. کد اخلاق، اصالت‌نامه). List conflicts; the guide wins unless the owner decides otherwise.
2. Check against the research: every question or hypothesis is answered in a named section; method chapter has what the findings chapter will need.
3. Propose the fixed terms and symbols (one form each, with Persian and Latin).
4. After an explicit yes, write `thesis/01_chapter_map.md` from [references/chapter-map-template.md](references/chapter-map-template.md) with `Status: LOCKED`. From then on changes go only through its change log.
5. Give the owner the locked structure as a Word file too (`thesis/structure.docx`), using `anthropic-skills:docx` or the Word converter of the reports.

## Rules
- Never invent a requirement of a university; if the guide was not given, say the structure follows common practice and must be checked.
- Do not write chapter text here; that is `novarvand-Thesis-Writing`.
- If the owner wants a paper or a book from a finished thesis: `novarvand-Article-Thesiss` or `novarvand-Book-Thesiss`.

## Hand-off
Open `novarvand-Thesis-Writing`; it reads `thesis/00_spec.md` and `thesis/01_chapter_map.md`.
