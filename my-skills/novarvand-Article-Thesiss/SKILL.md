---
name: novarvand-Article-Thesiss
description: "نوآروند، مقاله: استخراج مقالهٔ کامل از پایان‌نامه. Reads a master's thesis or PhD dissertation, says which papers it can give, takes the article structure chosen in novarvand-Article-Structure, maps every part to its place in the thesis and writes the complete paper. Data, methods, results and numbers come only and exactly from that thesis; a script checks each number in the paper against the thesis text and tables. Literature may be updated with real, verified sources; text and presentation may be improved. Triggers: نوآروند استخراج مقاله از پایان‌نامه، مقاله از پایان‌نامه، استخراج مقاله از رساله، تبدیل پایان‌نامه به مقاله؛ paper from thesis, extract article from dissertation, thesis to paper. Not for writing a thesis (novarvand-Thesis-Writing) or turning a thesis into a book (novarvand-Book-Thesiss)."
---

# Novarvand - Article - Thesiss

Turns a finished thesis into a complete journal article. The job is to select, condense, rewrite and reorganise; not to create results. Talk to the owner in Persian; write the paper in the chosen language.

## Show first (Persian, one line)
«نوآروند، استخراج مقاله از پایان‌نامه | ساختار از `novarvand-Article-Structure` | داده فقط از همین پایان‌نامه»

## The data lock (overrides every other request)
1. **From the thesis only, unchanged**: sample, data, instruments, method as it was done, settings, equations, results, tables, test values, themes and quotes.
2. No new analysis, number, figure or robustness test. If the structure or a reviewer would expect one that the thesis lacks, write it in `gaps.md` and ask: the owner supplies it, or the item is dropped, or it becomes a limitation.
3. No rounding beyond the thesis unless the whole column is rounded the same way and the owner agrees. No unit change without showing the calculation.
4. If the thesis contradicts itself (text against table, abstract against chapter 4), do not choose: show both places and ask.
5. Negative and non-significant results that answer the paper's question stay in.
6. **May be improved**: title, argument, order, language, clarity of tables and figures (same values), and literature with newer real sources. Anything added that is not in the thesis is marked `added` in the source map.

## Step 1 - Read the thesis
Ask for the file (Word preferred; PDF is possible but tables must be checked by eye) and any raw data or original figures. Read all of it, chapter by chapter, with `anthropic-skills:docx` or `anthropic-skills:pdf`. Never work from the abstract alone. Write `paper/thesis_digest.md`: questions and hypotheses, method, sample, every result table with its number and page, figures, key terms, stated limitations, and contradictions found.

Ask once, only what is missing: field, target journal, language, citation style, author order (the owner decides), whether parts were already published, literature permission (thesis references only | owner's list | search newer sources).

## Step 2 - Which paper?
Offer 1-3 realistic papers with: working title, question, thesis parts used, strength, weakness, fitting article type and journals level. One paper, one main message. Warn against slicing one result into thin papers. The owner chooses.

## Step 3 - Structure and map
1. Open `novarvand-Article-Structure`, Step 0: field menu, full structure, the owner's changes.
2. Build the map as in [references/workflow.md](references/workflow.md): for each paper section the thesis chapter, section, page and table it comes from, data-based or literature-based, and the operation (summarise | rewrite | condense).
3. List what is left out and where it goes (Supplementary or dropped). Wait for approval, then lock.

## Step 4 - Write the complete paper
Open `novarvand-Article-Writing` first (language, voice, references, style checks); the data lock above stays in force.

Follow the section loop and the writing rules of `novarvand-Article-Structure` (`writing-rules.md`, the chosen profile, `checklists.md`, `continuity-note.md` in its `references` folder). Order: Methods, Results, Introduction, Literature, Discussion, Conclusion, Abstract, Title.

Default is one section per turn with approval. If the owner says "write all of it", write all sections in order, check after each one, and stop only for a missing value or a contradiction.

Condensing guide: a thesis of 100-200 pages becomes 6,000-9,000 words. Chapter 1 and 2 shrink to introduction and literature; textbook definitions go; chapter 3 keeps what is needed to repeat the study; chapter 4 keeps the tables that answer the question; chapter 5 feeds discussion and conclusion. Do not copy paragraphs: rewrite them.

## Step 5 - Check the numbers
After every data-based section and at the end:

```
python scripts/check_numbers.py --source thesis.docx --target paper/sections --report paper/number_check.md
```
It reads text and tables, understands Persian digits, and lists every number in the paper that is not in the thesis. Explain or correct each one (references, years and word counts are normal exceptions). "Found" only means the value exists somewhere in the thesis: so also compare each results table with its original cell by cell, and say that it was done.

Then run `--residue` to find leftover thesis wording.

## Step 6 - Finish
`paper/final_checks.md` as in the workflow file, the source map, `number_check.md`, and the full manuscript as a Word file. Tell the owner how many numbers were checked, what was added from outside the thesis, what stays `[Citation needed]`, and what a co-author must confirm.

## Disclosure and rights
- The article text does not mention the thesis, by the owner's rule. That is about style, not secrecy: many journals ask whether the work comes from a thesis and some require it in the title page, acknowledgements or cover letter. Check the target journal, and prepare that sentence separately (`paper/disclosure.md`). If the journal requires it in the manuscript, the journal's rule wins.
- Text that overlaps a thesis in an open repository will show in a similarity report; rewriting and disclosure solve it.
- The supervisor and others who contributed must agree on authorship. Adapted figures and questionnaires of others need permission.
