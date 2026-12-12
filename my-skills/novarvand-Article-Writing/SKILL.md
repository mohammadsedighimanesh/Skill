---
name: novarvand-Article-Writing
description: "نوآروند، مقاله، گام ۳: نگارش علمی و انسانی مقاله با منبع واقعی. Asks first: Persian or English, citation style, whose voice (the owner's earlier papers or sample papers of the field or journal), where sources come from; then writes or rewrites each section in precise specialist prose without stock AI wording or repetition. Every borrowed sentence is tied to an exact passage of a real source, every DOI is checked, retracted papers are caught. Triggers: نوآروند نگارش مقاله، نگارش مقاله، نوشتن متن مقاله، بازنویسی مقاله، ویرایش علمی، طبیعی کردن متن علمی، رفع تکرار، رفرنس واقعی، بررسی DOI، بررسی منابع؛ article writing, academic prose, rewrite section, real references, verify DOI, check citations. Not for structure (novarvand-Article-Structure) or books (novarvand-Book-Writing)."
---

# Novarvand - Article - Writing

Turns a locked structure and real sources into prose that a specialist would sign, in Persian or English. Also works alone on a text the owner brings (rewrite, edit, reference check). Talk to the owner in Persian.

## Show first (Persian, one line)
«نوآروند، مقاله، گام ۳ از ۳: نگارش | ساختار: `novarvand-Article-Structure` | از پایان‌نامه: `novarvand-Article-Thesiss` | کتاب: `novarvand-Book-Writing`»

## Step 1 - Ask (one message, options with defaults, skip what is known)
1. **Language:** Persian | English. Always ask if not stated. Not both in one file.
2. **Job:** write from the structure | rewrite or edit the owner's text | check references only.
3. **Citation style:** APA 7 | IEEE | Vancouver | Harvard | Chicago | MLA | the journal's own.
4. **Sources:** the owner's files | find real ones with the owner's permission | both.
5. **Voice:** the owner's own earlier papers (best) | 3-5 good papers of this field or journal | neutral academic.
6. **Person and terms:** "we" or impersonal; Persian equivalents or Latin terms; fixed glossary.

Save in `paper/writing_spec.md`. If `paper/01_reference_map.md` is missing and the job is a full paper, open `novarvand-Article-Structure` first. If the paper comes from a thesis, the data lock of `novarvand-Article-Thesiss` stays in force.

## Step 2 - Voice card
Read the samples in full. Write `paper/voice_card.md` as in [references/prose.md](references/prose.md): how sections open, sentence length, verbs used for claims, connectives, hedging, term density. Learn habits; never copy sentences. For one target journal, take 3-5 of its recent papers of the same type.

## Step 3 - Sources before sentences
Follow [references/sources.md](references/sources.md). In short:
1. Put full texts in `paper/sources/`. List references in `paper/references.md`.
2. Before writing a section, fill `paper/evidence.csv`: for each planned borrowed statement the reference, page and the **exact passage**. No passage, no sentence.
3. Write the statement from the passage, with the same numbers, scope and certainty. Reading only an abstract supports only what the abstract says.
4. A gap is marked `[Citation needed]` and reported. It is never filled from memory.

## Step 4 - Write one section
Use the section order, budget and loop of `novarvand-Article-Structure` (Step 3) and its `references/writing-rules.md`. For the prose itself open **one** language skill:

| Language | While writing | Editing pass |
|---|---|---|
| Persian | `persian-writing` (its `references/academic.md` and `writing-style.md`) | the same, with its `fa_lint.py` |
| English | `academic-humanizer` (Layers 1-5) | `sciwrite`, section review |
| English, computer science | also `research-paper-writing`, the file of that section | `sciwrite` |

Other installed helpers, only when needed: `scientific-writing` (reporting guidelines), `venue-templates` (journal format), `humanizer:humanizer` (English, last light pass).

On conflict: honesty rules, then the owner's choice, then the journal, then `writing-rules.md`, then the helper skill. Helpers never change a number, a citation, a term or the strength of a claim.

## Step 5 - Check the section
Paths are relative to this skill's folder.
```
python scripts/check_style.py --text paper/sections --keep paper/terms.txt --report paper/style_check.md
python scripts/check_evidence.py --evidence paper/evidence.csv --sources paper/sources --report paper/evidence_check.md
python scripts/check_refs.py --refs paper/references.md --text paper/sections --report paper/ref_check.md
```
- **Style:** fix stock wording and repeated phrases by saying the specific thing, not by swapping synonyms. Technical terms in `terms.txt` stay identical everywhere. A flagged word with a technical meaning stays.
- **Evidence:** every row must be `FOUND`. Then read each pair yourself: does the passage support this sentence, at this strength, for this population? The script cannot judge that.
- **References:** `NOT FOUND`, `WRONG DOI`, `RETRACTED`: correct or remove. `MISMATCH`: correct the entry from the record. `ADD DOI`: confirm it is the same work, then add. `BY HAND`: record ISBN or page link. `UNCHECKED`: run again; never report it as checked.

Read the section once aloud in your head as a reviewer of the field: is there a sentence that could stand in any paper? Make it specific or delete it.

## Step 6 - Report (Persian)
Language and style used; words against budget; claims with evidence found / missing; references checked, corrected, removed, by hand; stock words removed; what the owner must confirm. Wait for approval before the next section.

## Limits to say honestly
- The aim is good specialist prose. It is not a promise about AI-detector scores, which are unreliable, and it is not a way to hide AI use: many journals ask for a statement of AI assistance. Prepare it in `paper/disclosure.md` when the journal requires it.
- The author must read and own every sentence.
- Data, results and methods come only from the owner.
