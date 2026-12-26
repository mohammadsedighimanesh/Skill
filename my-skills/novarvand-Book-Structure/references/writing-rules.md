# Writing rules (scientific / educational book)

## Structure of each concept
1. Precise definition (with source when the policy is in-text).
2. Layered explanation: simple (with an analogy), intermediate (technical detail), advanced (formula or formal model where the subject has one).
3. Several varied examples, from simple to complex, linked to real applications.

Each chapter builds on the previous one and prepares the next. End each main section with a short wrap-up of key points.

## Tone and tense
- Formal, scientific and educational; clear for the declared audience. Technical terms at first use get a plain equivalent in parentheses.
- Stable facts, definitions, theories: present. Reports of studies and past work: past. Implications and future applications: present or future. Step-by-step processes: simple present.
- Full sentences and coherent paragraphs; no headline-style writing unless the content is a list by nature (steps of an algorithm, checklists). The key-points block at chapter end is the allowed exception.
- Natural transitions between paragraphs and sections; vary sentence length; avoid generalities and unsupported claims.
- Banned phrases (English): "It is important to note that", "Furthermore", "Moreover", "In addition", and decorative "robust", "comprehensive", "leverage".
- Banned phrases (Persian filler): «لازم به ذکر است که»، «شایان ذکر است که»، «بدیهی است که»، «در این راستا»، and decorative «جامع»، «قدرتمند».

## Citation policy (from the spec, uniform across the book)
- **In-text + list:** cite every borrowed definition, theory and data point in text; list each with full details and DOI/URL/ISBN at chapter end.
- **End list only:** no in-text citations, but every statement still rests on real sources; give the list at chapter end and merged at book end.
- In both: real sources only; `[Citation needed]` where support is missing.
- Patterns: APA7 (Surname, 2023) / (نام‌خانوادگی و همکاران، ۱۴۰۲); MLA9 (Surname 12); IEEE [1] in order of first citation; Chicago 17th author-date (Surname 2023, 12). DOI as full URL.

## Boxes
Mark them in the chapter file as `> [!def]`, `> [!note]`, `> [!example]` ... (`box-design.md`). A box holds one item that already has that role; the argument itself stays in the text. `iran` and `world` boxes carry a date and a real source.

## Figures and tables
- Only when needed: complex relations, numeric data, processes, multi-way comparisons.
- Only from real data or real sources. Each: number by chapter (Figure 3.2), title, in-text reference, source/adaptation note.
- `Figure sourcing` list at chapter end: which source or user output each figure comes from; diagrams to redraw as draw.io (mxGraph) XML saved in `book/figures/`.
- Format for the target software (Word or LaTeX); HTML only on explicit request.
