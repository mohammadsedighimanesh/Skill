# Layout and typography

These are working defaults. The publisher's guide always wins: ask for it. Settings are saved in `book/layout.json` and used by `scripts/book_docx.py`.

## Trim sizes
| نام | اندازه (سانتی‌متر) | کاربرد | کلمه در صفحهٔ پر، تقریبی |
|---|---|---|---|
| رقعی `roqei` | 14.5 × 21.5 | عمومی، ادبی | 250 |
| وزیری `vaziri` | 16.5 × 23.5 | دانشگاهی و علمی (پیش‌فرض) | 300 |
| رحلی `rahli` | 21 × 28.5 | مصور، راهنما | 475 |
| `a4` | 21 × 29.7 | جزوه | 500 |
| `6x9` | 15.24 × 22.86 | English trade and academic | 430 |
| `7x10` | 17.78 × 25.4 | English textbooks | 520 |

Printers trim a little differently (رقعی 14×21, وزیری 17×24): confirm with the printer. The word counts were measured on plain test pages built by `book_docx.py` with its defaults (vaziri: 300 words at 13.5 pt, 314 at 13 pt, 376 at 12 pt; the owner's own plan of 55,000 words in 150 pages needs about 367, so a 12 pt body). Real text differs: measure one laid-out chapter and pass it with `--wpp`. Figures, tables, formulas and exercises lower it; `page_budget.py` subtracts a share for them.

## Persian defaults
- Body: B Nazanin or B Lotus 13-14 (vaziri 13.5); Latin text inside: Times New Roman.
- Chapter title: B Titr 20; section: B Titr 14; subsection: bold 13.5; caption 11; footnote 10.
- Line spacing 1.15-1.3; first-line indent 0.5 cm, none after a heading; right to left. Only running Persian text is justified; code, formulas and English are left to right and not justified (`box-design.md`, "Alignment").
- The owner's AI book series uses B Mitra for all Persian text, headings included.
- Persian digits in text; half-space (نیم‌فاصله) in می‌شود، کتاب‌ها؛ Persian ک and ی; quotation marks « ».
- Foreign name or term: Persian in the text, original in a footnote or glossary at first use.
- Tables right to left; formulas left to right.
- The B fonts draw «هٔ» (ه plus a separate hamza) badly; the script writes it as «ۀ» for them.
- Give fonts by name only. Check that the font is installed and that its licence allows the planned printing.

## English defaults
Body: Times New Roman, Garamond or Cambria 11 (6x9) or 11.5 (7x10); headings in the same family, bold; line spacing 1.1-1.2; first-line indent 0.5 cm; curly quotes; serial comma consistent.

## Page
- Mirrored margins: inside 2.2, outside 1.8, top 2.0, bottom 2.0 cm; more than 300 pages: inside 2.5.
- A chapter starts on a new page (odd page if the publisher wants it: set by hand).
- The script numbers all pages in one sequence; roman or abjad front-matter numbers are set by hand.
- Figures and tables are numbered by chapter (Figure 3.2). Figure caption below, table title above. Images at least 300 dpi.

## layout.json
```json
{"title": "", "author": "", "lang": "fa", "trim": "vaziri",
 "body_font": "B Nazanin", "latin_font": "Times New Roman", "heading_font": "B Titr",
 "body_size": 13.5, "h1": 20, "h2": 14, "h3": 13.5, "line_spacing": 1.2,
 "margins_cm": {"inside": 2.2, "outside": 1.8, "top": 2.0, "bottom": 2.0}}
```
`"boxes": false` turns the coloured design off, `"guide": false` only its guide page (`box-design.md`). Every key is optional; missing keys take the default of the language.
