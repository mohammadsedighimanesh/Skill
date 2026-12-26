---
name: novarvand-Book-Writing
description: "نوآروند، کتاب، گام ۳: نگارش علمی و انسانی کتاب با منبع واقعی. Asks first: Persian or English, kind of book and reader, citation style and policy, whose voice (the owner's writing or good books of the field); then writes or rewrites each chapter in clear specialist prose with examples that teach, without stock AI wording and without repeating ideas between chapters. Every borrowed statement is tied to an exact passage and page of a real source; DOI and ISBN are checked. Triggers: نوآروند نگارش کتاب، نگارش کتاب، نوشتن فصل کتاب، بازنویسی فصل، ویرایش کتاب علمی، لحن کتاب، انسانی نوشتن کتاب، رفع تکرار کتاب، منابع کتاب، کادر و رنگ کتاب؛ book writing, write chapter, rewrite chapter, textbook prose, humanize book text, book references. Not for chaptering (novarvand-Book-Structure), articles (novarvand-Article-Writing) or novels (book-studio)."
---

# Novarvand - Book - Writing

Turns the locked outline into chapters that people read to the end. Also works alone on a chapter the owner brings. Non-fiction only. Talk to the owner in Persian.

## Show first (Persian, one line)
«نوآروند، کتاب، گام ۳ از ۳: نگارش | ساختار: `novarvand-Book-Structure` | از پایان‌نامه: `novarvand-Book-Thesiss` | مقاله: `novarvand-Article-Writing`»

Shared files live in the skill `novarvand-Article-Writing` (same skills folder): `references/prose.md`, `references/sources.md` and the three scripts. Read the two references before the first chapter.

## Step 1 - Ask (one message, options with defaults, skip what `book/00_spec.md` already says)
1. **Language:** Persian | English. Always ask if not stated.
2. **Job:** write from the outline | rewrite or edit the owner's chapter | check references only.
3. **Reader and register:** textbook | professional handbook | scientific monograph | general reader.
4. **Citation:** style (APA 7 | IEEE | Vancouver | Harvard | Chicago | MLA | publisher's own) and policy (in text + list | notes | end list only).
5. **Sources:** the owner's files | find real ones with permission | both.
6. **Voice:** the owner's own writing (best) | 2-3 good books of this field | neutral. A translated book is a poor model for Persian prose.

Save in `book/writing_spec.md`. No locked `book/02_outline.md` and the job is a whole book: open `novarvand-Book-Structure` first. Thesis as source: the data lock of `novarvand-Book-Thesiss` stays.

## Step 2 - Voice card and sample
Write `book/voice_card.md` as in `prose.md`. Then write **one sample of 500-800 words** from a middle chapter and let the owner correct the tone. Put the corrections in the voice card. Only then write chapters.

## Step 3 - Evidence for the chapter
As in `sources.md`, with `book/sources/`, `book/evidence.csv` and `book/references.md`. Books need the **page** of every source and the ISBN and edition of every cited book. With an end-list-only policy the evidence table is still filled: the reader does not see it, the author can prove it.

## Step 4 - Write one chapter or section
Follow Step 4 of `novarvand-Book-Structure` and its `references/writing-rules.md`. Language skill: Persian `persian-writing` (`references/writing-style.md`; `academic.md` for a monograph; `content-structures.md` for teaching text); English `academic-humanizer` for scientific books, `narrative-nonfiction` for general readers, then a `sciwrite` editing pass. Open only the one needed.

What a book needs and a paper does not:
- **A reason to turn the page.** Start from a question, a case or a mistake people make, not from a definition or the history of the field.
- **One running example** that grows through the chapter. Cases are real with a source, or openly labelled as made up («مثال فرضی»).
- **Explain in layers:** the idea in plain words, then the precise term, then the formula or model, then where it fails.
- **Different shapes for chapters.** The outline parts are fixed, the first sentence and the way in are not. Do not open or close every chapter the same way.
- **No second explanation.** `continuity.md` lists what was explained, examples used and phrases already used. Refer back by chapter number.
- **Earned emphasis.** Boxes follow the owner's fixed colour design: read `references/box-design.md` of `novarvand-Book-Structure` and mark them as `> [!def]`, `> [!note]`, `> [!example]`, `> [!step]`, `> [!error]` ... Use only the kinds listed in the spec, one or two on a page, and only for text that already has that role. `iran` and `world` need a date and a real source; invented examples are always `example` («مثال فرضی»). Lists only for steps and comparisons.
- **A finished Word book** that only needs the look: same file, section "A book that is already finished in Word". Words stay as they are.

## Step 5 - Check
Run the three scripts from `novarvand-Article-Writing/scripts` (read that skill's Step 5 for what each result means):
```
python <skills>/novarvand-Article-Writing/scripts/check_style.py --text book/chapters --keep book/terms.txt --report book/style_check.md
python <skills>/novarvand-Article-Writing/scripts/check_evidence.py --evidence book/evidence.csv --sources book/sources --report book/evidence_check.md
python <skills>/novarvand-Article-Writing/scripts/check_refs.py --refs book/references.md --report book/ref_check.md
```
Run style on the **whole** `chapters` folder: repetition between chapters is what readers notice. Books usually end as `BY HAND` in the reference check: confirm author, title, year, edition and ISBN on the publisher's or national library's page and note the link.

## Step 6 - Report (Persian)
Words against the chapter's share; claims with evidence found / missing; references checked / corrected / by hand; repeated phrases removed; made-up examples listed; what the owner must confirm. Wait for approval before the next chapter. After the last chapter go back to `novarvand-Book-Structure`, Step 5, for the final checks and the Word file.

## Limits to say honestly
The aim is good prose, not an AI-detector score, and not hiding AI use: ask the publisher about its AI policy. The author must read and own the text. Long quotations, figures and tables of others need permission.
