# thesis/00_spec.md: fields

Ask only the fields the user has not already given. Ask in Persian, show the options, offer the default.

```markdown
# Thesis spec
Status: DRAFT | LOCKED

- Topic (موضوع پژوهش):
- Field / specialization (رشته/گرایش):
- Degree (مقطع): MSc | PhD                         # default: MSc
- University and internal style guide (دانشگاه/شیوه‌نامه داخلی):   # attach the guide if available
- Writing language (زبان نگارش): Persian | English  # default: Persian
- Citation style (سبک استناد): APA7 | MLA9 | IEEE | Chicago (17th, author-date)   # default: APA7
- Page numbers in citations (الزام شماره صفحه): yes | no         # default: only for direct quotes
- Minimum citations per paragraph in literature-based chapters (کف ارجاع): 1 | 2 | ...   # default: 1
- Quotation policy (سیاست نقل‌قول): paraphrase first; direct quote only when necessary   # default
- Source scope (دامنه منابع): user's sources only | all databases   # default: all databases
- Chapter conclusions (سیاست نتیجه‌گیری فصل‌ها): every chapter | final chapter only | none for middle chapters   # default: every chapter
- Classic (older) sources (منابع کلاسیک): allowed | limited       # default: limited, with justification
- Ethics / IRB (ملاحظات اخلاق): approval code, consent, anonymity, or "not applicable"
- Fixed keywords and terms (کلیدواژه‌ها و اصطلاحات ثابت):
- Research questions / hypotheses (پرسش‌ها/فرضیه‌ها):
- Total target length (حجم هدف): words or pages     # optional; used to split targets per chapter
- Output format (خروجی): Word | LaTeX               # default: Word
```

## Allowed databases (when scope = all databases)
Scopus, Web of Science, ScienceDirect, Springer, Wiley, Taylor & Francis, SAGE, JSTOR, IEEE Xplore, PubMed, PLOS and similar peer-reviewed sources. Iranian: SID, Magiran, Noormags (نورمگز), IranDoc (ایرانداک), CIVILICA, Ensani.ir, ISC.

When scope = user's sources only, use nothing else; mark gaps `[Citation needed]`.
