# book/00_spec.md: fields

Ask only the fields the user has not already given. Ask in Persian, show options, offer the default. Fields marked (stage 1) are used by `novarvand-Book-TopicSearch`.

```markdown
# Book spec
Status: DRAFT | LOCKED

- Field and general topic (حوزه و موضوع کلی):
- Book type (نوع کتاب): research/scientific | academic textbook | professional | educational | popular science
- Audience and level (مخاطب و سطح): beginner | intermediate | advanced | general-to-specialist
- Language (زبان): Persian | English | bilingual          # default: Persian
- Angle or emphasis (زاویه/تأکید، اختیاری): applied, project-based, introductory, advanced, ...
- Source time window (stage 1) (بازهٔ زمانی منابع): default last 5 years
- Number of title proposals (stage 1) (تعداد عنوان): default at least 4
- Selected title, Persian / English (عنوان منتخب):
- Book goal (هدف کتاب):
- Target length (حجم هدف): pages (and the words from page_budget.py)
- Trim size (قطع): vaziri | roqei | rahli | a4 | 6x9 | 7x10      # default: vaziri
- Layout (قلم، اندازه، فاصلهٔ سطر، حاشیه): see layout.md; saved in book/layout.json
- Proposed number of chapters (تعداد فصل پیشنهادی کاربر):
- Mandatory parts of every chapter (اجزای اجباری فصل): default chapter introduction + body + chapter summary; optional: learning goals, worked examples, exercises, key terms, further reading
- Boxes (کادرهای کتاب): the 6-10 kinds used in this book, from box-design.md; default for textbooks: learn, def, note, formula, example, step, error
- Citation policy (سیاست ارجاع): in-text + list | end list only     # default: in-text + list
- Citation style (سبک استناد): APA7 | MLA9 | IEEE | Chicago (17th)  # default: APA7
- Fixed keywords and terms (کلیدواژه‌ها و اصطلاحات ثابت):
- Output format (خروجی): Word | LaTeX                    # default: Word
```

## Allowed sources
- Scientific / academic / professional: Scopus, Web of Science, IEEE Xplore, PubMed/MEDLINE, ScienceDirect, SpringerLink, Wiley, Taylor & Francis, ACM DL, ACS, Nature and similar. Iranian: SID, Magiran, CIVILICA, Noormags (نورمگز), IranDoc (ایرانداک).
- General / educational (in addition): reputable and best-selling books of the field from known publishers, specialist magazines and journals, reports of credible institutions.
- Anything that cannot be verified: `[Citation needed]`; never invent it.
