# Colour, icon and box design

The owner's fixed look for books («راهنمای رنگ‌ها و کادرهای کتاب»). On by default in `scripts/book_docx.py`; `"boxes": false` in `layout.json` gives a plain book (use it when the publisher has its own template). `assets/box-template.docx` is the same design as a Word file: guide page, one ready box of every kind to copy, colour codes, and a request text to send along with a finished book.

## Boxes
The first eleven are the owner's own set. The rest are additions for technical books.

| Markup in the chapter file | Name | English name | Bar / body | Use |
|---|---|---|---|---|
| `> [!learn]` | در این فصل می‌آموزید | In this chapter | 1F4E79 / EAF2FA | once, right after the chapter title |
| `> [!def]` | تعریف | Definition | 1D4FD8 / E8EFFD | first exact definition of a main term |
| `> [!note]` | نکته | Note | 8F5E0A / FEF6DC | one fact the rest depends on |
| `> [!formula]` | فرمول | Formula | 3B2FA0 / ECEBFA | every displayed formula; first line the formula, then the meaning and unit of each symbol |
| `> [!example]` | مثال فرضی | Made-up example | 2A7A50 / E8F5EE | invented names and numbers, openly labelled |
| `> [!step]` | حل گام‌به‌گام | Step by step | 1F6F8B / EEF7FA | a worked calculation, after its data; numbered lines |
| `> [!error]` | خطای رایج | Common mistake | C22F2F / FCECEB | a frequent mistake: wrong, then right |
| `> [!iran]` | در ایران | In Iran | 9A3412 / FCEFE6 | law, market or practice in Iran; **date and source required** |
| `> [!world]` | از دنیای واقعی | From the real world | 35506B / EDF0F4 | a real event; **source required** |
| `> [!desk]` | روی میز مدیر | On the manager's desk | 6D3FB5 / F2ECFB | a decision or question for a manager; management books |
| `> [!case]` | پرونده مشترک | Running case | 0F6B66 / E3F3F1 | the running case that grows through the book |
| `> [!map]` | جایگاه فصل | Where we are | 4A5568 / EEF0F3 | link to the chapters before and after |
| `> [!goal]` | هدف و مسئله | Goal and problem | 334E9E / EAEEF9 | aim of a workshop or project |
| `> [!tip]` | نکته عملی | Practical tip | 0E7490 / E3F4F8 | practical advice |
| `> [!insight]` | خوانش نتیجه | Reading the result | 4D6B1A / F0F5E3 | what a number or chart means and does not mean |
| `> [!warn]` | هشدار | Warning | B45309 / FEF1E0 | harm to data, money or safety |
| `> [!check]` | بررسی سریع | Quick check | 86308F / F8EAF9 | short question with its answer, mid-chapter |
| ` ```python ` | کد | Code | 2F3E4E / F3F5F7 | a program the reader can run |
| ` ```output ` | خروجی | Output | 5B6B7C / F8F9FA | what it prints |
| table under a «جدول n-m: …» line | جدول | Table | 1F4E79 / EEF4FA | comparison |
| `> [!answer]` | پاسخ | Answer | 2A7A50 / EAF5EE | answers of end-of-chapter questions |

```
> [!example] مثال دستی
> First paragraph.
> - an item
> 1. a numbered step
```
Text after `]` replaces the name on the bar («مثال دستی», «گام ۲: پاک‌سازی»); colour and icon stay. A plain `>` paragraph becomes a note. A line «کد ۲-۱: …» or «خروجی …» with a number right above a ``` block becomes its bar.

## Choosing
1. Fix the list of boxes for the whole book in `00_spec.md`, 6 to 10 kinds. The guide page before the first chapter is built from the kinds really used.
2. A box holds text that already has that role. Never invent a law, event or case to fill a box: no material, no box.
3. One or two boxes on a page, up to about eight lines each, not two in a row (except example followed by step). The main argument stays outside the boxes.
4. Never change a colour, icon or meaning from chapter to chapter or between volumes of a series. No new colours.

## Alignment
- Running Persian text: right to left, justified.
- Code, output, formulas, English paragraphs: left to right, never justified (formulas centred).
- Titles, bars, list items: right-aligned.
- A Persian paragraph that long Latin words would tear apart: right-aligned. The script does this for mostly-Latin paragraphs and long unbreakable pieces. The others can only be seen in the PDF:

```
powershell -ExecutionPolicy Bypass -File scripts/to_pdf.ps1 -Docx C:\full\path\book\Title.docx
python scripts/check_gaps.py --chapters book/chapters --pdf book/Title.pdf --ragged book/ragged.txt
python scripts/book_docx.py --chapters book/chapters --layout book/layout.json --ragged book/ragged.txt --out book/Title_2.docx
```
Then make the PDF again and repeat until no line is listed. `to_pdf.ps1` needs Word on Windows (it also fills the contents); `check_gaps.py` needs `pymupdf`.

## A book that is already finished in Word
Keep its words, footnotes and formulas; change only the look. Work on a copy, compare text, footnote count and picture count before and after, and put only text into a box that already has that role. Boxes can be copied from `assets/box-template.docx`.

## Look at the pages
Guide on one page; no bar alone at the foot of a page; no box broken without need; icons visible; no wide gaps between words; code from the left.
