---
name: novarvand-Book-Thesiss
description: "نوآروند، کتاب: تبدیل کامل پایان‌نامه یا رساله به کتاب. Reads the whole thesis and rebuilds it as a real book: new chaptering, thesis-only parts removed or turned into readable content (problem statement, hypotheses, methodology chapter, approval pages), new voice and reader, page count, trim size and fonts; then writes all chapters and builds the Word file. Results and numbers stay exactly those of the thesis, checked by a script; background, examples and newer literature may be added from real, marked sources. Triggers: نوآروند کتاب از پایان‌نامه، تبدیل پایان‌نامه به کتاب، کتاب از رساله، چاپ پایان‌نامه؛ thesis to book, dissertation to book, turn thesis into a book. Not for a paper from a thesis (novarvand-Article-Thesiss) or a book without a thesis (novarvand-Book-Structure)."
---

# Novarvand - Book - Thesiss

A book is not a bound thesis. The thesis proves ability to a committee; the book helps a reader. This skill does the whole conversion. Talk to the owner in Persian.

## Show first (Persian, one line)
«نوآروند، کتاب از پایان‌نامه: خواندن، فصل‌بندی نو، نگارش کامل، فایل Word | قواعد کتاب از `novarvand-Book-Structure`»

## Data rule
Results, sample, numbers, tables and quotes of the owner's study come only from the thesis and stay unchanged. Teaching content, background, examples and newer literature may be added from real, verified sources and are marked `added` in the map. No new results. If the thesis contradicts itself, show both places and ask.

## Step 1 - Read and ask
1. Read the complete thesis, not only the abstract (`anthropic-skills:docx` or `anthropic-skills:pdf`). Write `book/thesis_digest.md`: core idea, chapters with real pages, key results and tables, figures, terms, contradictions, what is out of date.
2. Ask in one message only what is missing: reader (specialist, student, professional, general), page count and trim size, language, fonts, citation style, publisher, whether parts were already published and who holds the rights, how much new material may be added.
3. Say honestly whether the thesis carries a book. If it is narrow, offer: a broader book in which the study is one case, a short book, or a paper (`novarvand-Article-Thesiss`).

## Step 2 - Title and angle
Offer 3 book titles in place of the thesis title: no "the study of the effect of ... in the city of ...". Check for existing books with that title.

## Step 3 - New chaptering
1. Follow [references/thesis-to-book-map.md](references/thesis-to-book-map.md). Never keep the five-chapter thesis order.
2. Use `novarvand-Book-Structure` for the page budget, layout and the complete outline (all sections and subsections with pages).
3. Show two tables and wait for approval, then lock:
   - new outline: chapter, section, pages, thesis source (chapter, page), operation (move | rewrite | condense | expand | added)
   - every thesis part and its fate: where it went, or why it was removed. Nothing disappears silently.

## Step 4 - Write everything
Write chapter by chapter into `book/chapters/NN_<name>.md` with the writing rules, continuity file and checks of `novarvand-Book-Structure`. If the owner asked for the whole job at once, continue through all chapters without stopping, checking after each, and stop only for a missing value or a contradiction. Report progress truthfully; a long book may take several sessions, and `book/continuity.md` holds the state.

Rewrite, do not paste. Each chapter opens with a question or situation of the reader, explains, shows the evidence, gives an example and ends with key points. Mark boxes in the owner's fixed colour design (`references/box-design.md` of `novarvand-Book-Structure`): `def` for definitions, `insight` for the meaning of a result, `error` for common misreadings, `world` or `iran` for sourced cases. A number of the thesis stays the same inside a box; an invented example is always `example`, never mixed with thesis data.

## Step 5 - Check
Paths are relative to this skill's folder; give full paths for the thesis and the book.

```
python ../novarvand-Article-Thesiss/scripts/check_numbers.py --source thesis.docx --target book/chapters --report book/number_check.md
python ../novarvand-Article-Thesiss/scripts/check_numbers.py --residue --target book/chapters --report book/residue_check.md
```
Numbers from `added` sources will be listed: confirm each with its source. A matched number only proves that the value exists in the thesis; compare the results tables by eye too.

Then build the Word file with `scripts/book_docx.py` of `novarvand-Book-Structure`, run its PDF and torn-line check (`box-design.md`, "Alignment"), look at pages, and compare real and target page count. Finish with `book/final_checks.md`.

## Step 6 - Front matter and rights
- Preface: why this book, for whom, how to read it. One sentence saying that it grew out of the author's thesis (university, year) is honest and usual; leave it out only if the publisher says so.
- Thanks go to people as scholars, not to the committee in its formal role.
- Ask the owner to confirm: the university's rules on publishing the thesis, co-author or supervisor rights, journal copyright for published parts, permission for figures, questionnaires and long quotations of others, anonymity of participants. Do not decide these for them.
- Author biography, ISBN, فیپا and licences: only from the owner or publisher, never invented.

## Prose
Before writing the first chapter open `novarvand-Book-Writing` (language, voice, references, style checks); the thesis stays the only source of data and results.

