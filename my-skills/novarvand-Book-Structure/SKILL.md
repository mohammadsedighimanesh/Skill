---
name: novarvand-Book-Structure
description: "نوآروند، کتاب، گام ۲: فصل‌بندی دقیق و نگارش کتاب. Takes the title, page count, trim size, language, font and layout, turns pages into a word budget, sets the number of chapters, writes the complete outline (every chapter with all sections, subsections, pages, words, figures, tables, exercises), locks it with the writing rules, then writes the book chapter by chapter and builds the Word file in the book's page size, fonts and styles, with the owner's coloured boxes and icons. No fabricated data or references. Triggers: نوآروند ساختار کتاب، فصل‌بندی کتاب، سرفصل کتاب، ساختار کتاب، نوشتن کتاب علمی، کتاب درسی، تألیف کتاب، صفحه‌آرایی کتاب، الگوی رنگ و کادر کتاب، وزیری؛ book structure, book outline, chapters, textbook, write a book chapter, trim size. Not for choosing the title (novarvand-Book-TopicSearch), books from a thesis (novarvand-Book-Thesiss) or novels (book-studio)."
---

# Novarvand - Book - Structure

Plans a scientific, educational or professional book down to every subsection, locks plan and writing rules, then writes it. The owner's own prompt documents are the authority.

**Scope.** Non-fiction. Novels belong to `book-studio`. **Language.** Talk to the owner in Persian; write the book in the language of the spec. If the owner wants only the structure, stop after Step 3 and give it as a Word file.

## Show first (Persian, one line)
«نوآروند، کتاب، گام ۲ از ۳: فصل‌بندی | قبلی: `novarvand-Book-TopicSearch` | بعدی: `novarvand-Book-Writing` | کتاب از پایان‌نامه: `novarvand-Book-Thesiss`»

## Project files

All state lives in a `book/` folder in the working directory. Read it at the start of every turn.

| File | Role |
|---|---|
| `book/00_spec.md` | Locked variables (template: `references/spec-fields.md`) |
| `book/01_topic_options.md` | Title proposals from `novarvand-Book-TopicSearch` |
| `book/layout.json` | Page size, fonts and styles for the Word file |
| `book/02_outline.md` | Stage 2: chapter count and outline; `Status: LOCKED` after approval (template: `references/outline-template.md`) |
| `book/continuity.md` | Running continuity note, rewritten after every chapter/section (template: `references/continuity-template.md`) |
| `book/chapters/NN_<name>.md` | One file per chapter |
| `book/final_checks.md` | End-of-project checks (`references/checks.md`, part B) |

If `book/` already exists, resume: report in Persian the current stage, the chapters done, and what comes next. Skip stages the user has already completed (e.g. they bring their own title or outline).

## Workflow

### Step 1. Spec and layout
1. Ask only the **missing** fields from `references/spec-fields.md` in one short Persian list with options and defaults. Always settle: title, audience, **page count and trim size**, **Persian or English**, **fonts and sizes**, citation style, mandatory parts of each chapter, exercises or not.
2. Read `references/layout.md`, propose the layout for that trim size, and let the owner change each item. The look is the owner's colour and box design (`references/box-design.md`): choose the 6-10 boxes this book needs and write them in the spec; do not ask for approval of the colours.
3. Turn pages into words: `python scripts/page_budget.py --pages 200 --trim vaziri --chapters 8`. Show the result; it is an estimate until a sample chapter is laid out.
4. Write `book/00_spec.md` and `book/layout.json`.

### Step 2. Title
If there is no title, open `novarvand-Book-TopicSearch` first.

### Step 3. Chapter count and outline (then locked)
1. **Phase 1: check the chapter count.** Weigh the user's proposed number against the topic, level and target length. If balanced, go to phase 2. If not (chapters too heavy or too thin, or the sequence does not cover the topic), propose the optimal number with reasons, **do not write headings yet**, and wait for approval.
2. **Phase 2: complete outline.** For each chapter: title, goal in one line, what the reader can do afterwards, pages and words, and **all** sections and subsections (two levels, third only where needed), each with its own pages and a one-line note of its content, planned figures, tables, formulas, examples and exercises. Also the front matter (title page, legal page, preface, contents, lists) and back matter (glossary, appendices, references, index) with pages. Include the mandatory parts of every chapter (default: chapter introduction, body, chapter summary). Shares must add up to the target; order goes from basic to advanced with clear links between chapters.
3. Propose the list of key terms and symbols that must stay identical across the book.
4. Show the numbered outline and **wait for explicit approval**; then set `Status: LOCKED`.
5. Give the locked structure as a Word file too. It is the single source of truth. Never add, drop, rename or reorder chapters without an explicit request; log any change in its change log and update `continuity.md`.

### Step 4. Write one unit per turn
**Before the first unit open `novarvand-Book-Writing`.** It settles language, voice and sources, and adds the evidence, reference and style checks to every unit.

A unit is one chapter, or one section when the chapter's target is too long for one turn (over about 4,000 words: split along its headings and say so).

Before writing, read `00_spec.md`, `02_outline.md`, `continuity.md` and the end of the previous chapter. Use the user's sources or data for this chapter if given; otherwise find real sources (`paper-search:paper-search`, `citation-management`).

Write to `book/chapters/NN_<name>.md`:
1. One opening line: where the chapter sits in the outline and how it links to the chapters before and after.
2. The chapter text following `references/writing-rules.md` (concept structure, tone, tense, citation policy, figures).
3. `Key points` (3 to 5 bullets).
4. `References` for this chapter (when citations are enabled in the spec; with end-list-only policy, still list the sources used).
5. `Assumptions and open items`, with every `[Citation needed]` left in the text.

After writing:
1. Count the **real** words of the body with a command, e.g. PowerShell `((Get-Content <file> -Raw -Encoding UTF8) -split '\s+' | ? {$_}).Count` or `wc -w`.
2. Rewrite `book/continuity.md`.
3. Run the per-chapter check (`references/checks.md`, part A).
4. Report in Persian: file path, real word count against the chapter's share, the Yes/No check, open items, next unit. **Wait for approval.**

If the user edits or rewrites a chapter, re-read it and regenerate `continuity.md`.

### Step 5. Finish
After all chapters are approved, fill `book/final_checks.md`: merged bibliography, lists of figures, tables and appendices, remaining `[Citation needed]`, cross-chapter consistency, total length. Then build the book: `python scripts/book_docx.py --chapters book/chapters --layout book/layout.json --out book/<title>.docx` (page size, mirrored margins, fonts, heading styles, page numbers, contents field, boxes, guide page of the colours). Then run the PDF and torn-line check of `references/box-design.md`, "Alignment". Open the result, look at several pages, compare the real page count with the target, and report both.

## Core rules (from the user's prompts)
- **No fabrication.** Every fact, definition, number and example must be real and scientifically grounded. No invented data, statistics, trends, quotations or references. Only real sources with DOI, stable URL or ISBN. Where support is missing, write `[Citation needed]` and list it.
- **Citation policy** comes from the spec and stays uniform across the book: in-text + list, or end list only (no in-text citations, but content still built on real sources and listed).
- **Teach clearly.** Basic to advanced; balance theory and practice; define technical terms at first use with a plain equivalent in parentheses.
- **Natural, human tone.** Full sentences and coherent paragraphs; no headline-style writing unless the content is a list by nature; no filler or unsupported claims; no clichés (see `references/writing-rules.md`).
- **Consistency.** Terms, symbols, numbers, tense and citation style identical across chapters; check against `continuity.md`.
- **Figures and tables** only where needed and only from real data or sources; each numbered, titled, referenced in text and sourced; `Figure sourcing` list at chapter end; diagrams to redraw as draw.io (mxGraph) XML in `book/figures/`.

## Helper skills
- `paper-search:paper-search`: real scholarly sources for titles and chapters.
- `citation-management`: verify references and build the bibliography.
- `humanizer:humanizer`: optional pass for machine-like passages (never changes facts, numbers or citations).
- `anthropic-skills:docx`: Word details the script does not cover; for LaTeX, write `.tex` directly.
- Fiction: `book-studio` (`developmental-editor`, `chapter-writing`); narrative non-fiction: `narrative-nonfiction`.

## References
- `references/spec-fields.md`: variables, options, defaults, allowed sources.
- `references/layout.md`: trim sizes, words per page, fonts, styles, Persian and English typography.
- `references/box-design.md`: colours, icons, box markup, alignment, torn lines; `assets/box-template.docx` is the same as a Word file for the owner.
- `references/outline-template.md`: stage 2 outline format and change log.
- `references/continuity-template.md`: continuity note fields.
- `references/writing-rules.md`: concept structure, tone, tense, citation, banned phrases, figures.
- `references/checks.md`: per-chapter check (A) and final check (B).
