---
name: scientific-book-writer
description: "Plan and write a scientific, educational or non-fiction book: propose source-backed topics and titles, set the number of chapters and the outline, lock it, then write one chapter (or one section) per turn into files with a continuity file and a quality check. No fabricated data, numbers or references. Talks with the user in Persian; writes in the book's chosen language. Use for textbooks, academic, professional and popular-science books. Triggers: نوشتن کتاب علمی، کتاب آموزشی، کتاب درسی، فصل‌بندی کتاب، سرفصل کتاب، عنوان کتاب، تألیف کتاب؛ scientific book, textbook, non-fiction book, book outline, book title, write a book chapter. Not for novels or fiction (use book-studio skills)."
---

# Scientific book writer

Write a scientific or educational book as an experienced author and editor would: accurate, sourced, progressive from basic to advanced, clear for its audience. The user's own prompt documents are the authority; this skill turns their copy-paste workflow into files.

**Scope.** Scientific, academic, textbook, professional and educational non-fiction. Novels and fiction belong to the `book-studio` skills (for example `developmental-editor`, `chapter-writing`). Narrative self-help or story-led non-fiction can also use `narrative-nonfiction`.

**Language.** Talk to the user in Persian. Write the book in the language set in `00_spec.md` (often Persian). Control-file names and headings stay in English.

## Project files

All state lives in a `book/` folder in the working directory. Read it at the start of every turn.

| File | Role |
|---|---|
| `book/00_spec.md` | Locked variables (template: `references/spec-fields.md`) |
| `book/01_topic_options.md` | Stage 1: source-backed title proposals and comparison (template: `references/topic-options-template.md`) |
| `book/02_outline.md` | Stage 2: chapter count and outline; `Status: LOCKED` after approval (template: `references/outline-template.md`) |
| `book/continuity.md` | Running continuity note, rewritten after every chapter/section (template: `references/continuity-template.md`) |
| `book/chapters/NN_<name>.md` | One file per chapter |
| `book/final_checks.md` | End-of-project checks (`references/checks.md`, part B) |

If `book/` already exists, resume: report in Persian the current stage, the chapters done, and what comes next. Skip stages the user has already completed (e.g. they bring their own title or outline).

## Workflow

### Step 1. Spec
Ask only the **missing** fields from `references/spec-fields.md` in one short Persian list with options and defaults. Write `book/00_spec.md`.

### Step 2. Topic and title (only if the user has no title)
1. **Search first, then derive titles.** Scientific/academic/professional books: search scholarly databases (use `paper-search:paper-search`) for current trends and gaps. General or educational books: look at reputable books in the field, specialist magazines, reports of credible institutions, known publishers.
2. If live search is not available, say so plainly and ask the user for search results; derive titles only from that material. Never invent a trend, statistic or source.
3. Propose at least 4 distinct titles (or the number in the spec) using the template, each traceable to a real finding or source, matching the declared level and type.
4. Add the comparison table (scores out of 10) and a short recommendation; list any `[Citation needed]` markers. Save to `01_topic_options.md` and wait for the user's choice.

### Step 3. Chapter count and outline (then locked)
1. **Phase 1: check the chapter count.** Weigh the user's proposed number against the topic, level and target length. If balanced, go to phase 2. If not (chapters too heavy or too thin, or the sequence does not cover the topic), propose the optimal number with reasons, **do not write headings yet**, and wait for approval.
2. **Phase 2: outline.** For each chapter: title, share of the total words/pages, and body headings. Include the mandatory parts of every chapter (default: chapter introduction, body, chapter summary). Shares must add up to the target; order goes from basic to advanced with clear links between chapters.
3. Propose the list of key terms and symbols that must stay identical across the book.
4. Show the numbered outline and **wait for explicit approval**; then set `Status: LOCKED`.
5. The outline is the single source of truth. Never add, drop, rename or reorder chapters without an explicit request; log any change in its change log and update `continuity.md`.

### Step 4. Write one unit per turn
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
After all chapters are approved, fill `book/final_checks.md`: merged bibliography, lists of figures, tables and appendices, remaining `[Citation needed]`, cross-chapter consistency, total length. Then offer export.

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
- `anthropic-skills:docx`: export to Word; for LaTeX, write `.tex` directly.
- Fiction: `book-studio` (`developmental-editor`, `chapter-writing`); narrative non-fiction: `narrative-nonfiction`.

## References
- `references/spec-fields.md`: variables, options, defaults, allowed sources.
- `references/topic-options-template.md`: stage 1 proposal format and comparison table.
- `references/outline-template.md`: stage 2 outline format and change log.
- `references/continuity-template.md`: continuity note fields.
- `references/writing-rules.md`: concept structure, tone, tense, citation, banned phrases, figures.
- `references/checks.md`: per-chapter check (A) and final check (B).
