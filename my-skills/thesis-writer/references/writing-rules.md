# Writing rules (thesis)

## Style
- Formal, scholarly, precise and continuous prose. Each paragraph: topic sentence, evidence-based development, short wrap-up.
- Smooth transitions between paragraphs and chapters; no bullet-point writing in the body except where content is a list by nature (steps, criteria).
- Natural, human tone with varied sentence length; no generic filler, no exaggeration, no claim beyond the evidence.
- Terminology, tense and punctuation consistent throughout. Use the fixed terms from the chapter map.
- Banned phrases (English): "It is important to note that", "Furthermore", "Moreover", "In addition", and decorative use of "robust", "comprehensive", "leverage".
- Banned phrases (Persian equivalents): «لازم به ذکر است که»، «شایان ذکر است که»، «بدیهی است که»، «در این راستا» as filler, and decorative «جامع»، «قدرتمند».

## Voice and tense by chapter function
Third person, mostly active voice.

| Chapter | Tense | Tone |
|---|---|---|
| Introduction | problem statement and stable facts: present; objectives: present/future; work already done: past | clear, motivating |
| Theory and literature | theories and stable facts: present; what earlier researchers did: past | analytical and critical, not a list of summaries |
| Methodology | what was done: past, active; standard stable methods: may stay present | exact and reproducible; include ethics/IRB from the spec |
| Analysis and findings | results: past; pointing to tables/figures: present ("Table 4.2 shows") | objective, reporting; leave broad interpretation to the next chapter |
| Conclusions | recalling findings: past; lasting implications: present; recommendations and future work: present/future | no claim beyond the data |

## Citation rule
- Literature-based chapters: cite every borrowed claim, theory, definition and finding; meet the per-paragraph minimum from the spec.
- Work-based chapters: cite only for a direct quotation, a comparison with prior work, or a standard sourced method/criterion. No decorative citations.
- Real sources only, with DOI, stable URL or library identifier. Prefer the last five years; older classic works only as the spec allows and with a reason.
- Same author, same year: suffix a/b/c. Avoid secondary citation; if unavoidable, name both sources ("X, as cited in Y").
- Missing support: `[Citation needed]` or `[Citation needed: what is missing]`; list it in open items. Never fill the gap with an invented source.
- Page numbers when the spec requires them (always for direct quotes).

## In-text patterns
| Style | In-text | Notes |
|---|---|---|
| APA7 | (Surname, 2023); (Surname & Surname, 2023); 3+ authors: (Surname et al., 2023) / (نام‌خانوادگی و همکاران، ۱۴۰۲) | page: (Surname, 2023, p. 12) |
| MLA9 | (Surname 12) | page number without "p." |
| IEEE | [1], [2], numbered in order of first citation | list ordered by number |
| Chicago (17th, author-date) | (Surname 2023, 12) | |

- DOI as a full URL (https://doi.org/...). Keep "et al." / «و همکاران» and punctuation uniform. Titles stay in the source's language.
- Persian sources: use the Solar Hijri year as published; keep the same style rules.

## Figures and tables
- Only from the user's real data or a real source. Each has a number by chapter (Table 3.1), title, in-text reference and source/adaptation note.
- At the end of the chapter, a `Figure sourcing` list: for each figure, which user output or source it comes from, or, if it must be redrawn, draw.io (mxGraph) XML saved in `thesis/figures/`.
- Format for the target software (Word or LaTeX); HTML only on explicit request.
