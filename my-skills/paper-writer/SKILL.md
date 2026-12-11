---
name: paper-writer
description: "Write a Q1 journal research article section by section from the user's own code and results or from their thesis: ask only missing specs, lock a numbered reference map, write one section per turn into files, keep a continuity file and run quality checks. Profiles: engineering, business/accounting/finance, medical AI, sports science AI, CS/AI; concise or detailed mode. Never fabricates numbers, references or DOIs. Talks with the user in Persian; writes the manuscript in English or Persian. Use when the user wants to write, plan, continue or revise a journal paper or one of its sections. Triggers: نوشتن مقاله، مقالهٔ Q1، مقاله از پایان‌نامه، مقاله از نتایج، ساختار مقاله، نگارش مقالهٔ ژورنالی؛ write paper, Q1 paper, journal article, paper from thesis, paper from results, paper structure. Not for picking a topic (research-topic-finder) or writing a thesis (thesis-writer)."
---

# Paper writer

Write a journal article the way a senior Q1 reviewer, PhD supervisor and language
editor would write it: real results only, real sources only, continuous human prose,
no AI signature. The user's own guides are the authority; this skill turns their
copy-paste prompt workflow into files.

Talk to the user in Persian. Write the manuscript in the language set in the spec.
Keep messages short; put long material in files.

## Files to read

| When | Read |
|---|---|
| Always, before writing any section | `references/writing-rules.md` |
| Source is code/results/simulation output | `references/workflow-from-results.md` |
| Source is a thesis | `references/workflow-from-thesis.md` |
| After the profile is chosen | exactly one of `references/profiles/engineering.md`, `business-management.md`, `medical-ai.md`, `sports-science-ai.md`, `computer-science-ai.md` |
| Creating or updating continuity | `references/continuity-note.md` |
| After each section and at the end | `references/checklists.md` |

Choosing the profile: optimisation/system models → engineering; empirical
management, accounting, finance, economics → business-management; patient data →
medical-ai; athlete/movement/sport data → sports-science-ai; a new model, algorithm or
benchmark as the main contribution → computer-science-ai. Mixed cases: pick the
profile of the dominant scientific question and borrow single subsections from another
profile only if the user agrees; record this in the spec.

## Step 1 — Spec (ask only what is missing)

Read what the user already gave (message, files, an existing `paper/00_spec.md`).
Ask in one short Persian message only for the missing items:

1. Field / profile
2. Article type (research article, short communication, conference paper, …)
3. Target journal and publisher/template (Elsevier, Springer, Wiley, IEEE, Nature,
   MDPI, other) and any journal limits (words, references, abstract format)
4. Manuscript language (English | Persian)
5. Citation style (IEEE | APA | Harvard | Vancouver | Chicago | journal style)
6. Mode: concise (structure + word budget + key rules) or detailed (adds placement of
   each figure, table, equation, algorithm and per-subsection budgets)
7. Source: results/code (where are they?) or thesis (where is it?); literature input
   (paper list, PDFs, or permission to search with keywords/years/databases)

Length version (standard | compact | extended) follows from the journal; ask only if
unclear. If the user has no topic yet, suggest `research-topic-finder`. If they want a
thesis, not a paper, suggest `thesis-writer`.

Write `paper/00_spec.md` (all answers, profile, mode, length version, input locations,
the one-sentence contribution, and for empirical studies the fixed primary
outcome/metric/evaluation plan). If `paper/` already exists, read it and resume
instead of starting over.

## Step 2 — Reference map (then lock)

Build `paper/01_reference_map.md` from the profile, adapted to the journal's rules:

- numbered sections and subsections with word budgets (detailed mode: per subsection);
- for each section: type **data-based** or **literature-based** and its source
  (result files / thesis chapter / literature input); thesis workflow adds the
  thesis→paper mapping and the operation (summarise | rewrite | condense);
- planned figures, tables, equations and algorithms with their section and sequential
  numbers;
- key terms, symbols and method-component names to keep uniform;
- reference target from the count rule in writing-rules.md.

Show the user a short summary and ask for approval. After approval, write `LOCKED`
with the date at the top. A locked map changes only on the user's explicit request;
no section is added or removed unless the map marks it optional. Then create
`paper/continuity.md` from the template.

## Step 3 — One section per turn

For each section, in map order unless the user asks otherwise:

1. Read the map entry, `paper/continuity.md`, the profile part for this section, and
   the section's own inputs (result files, thesis chapter, literature).
2. If a data-based section lacks its data, ask for it and stop. If a
   literature-based section lacks sources, ask, or search only if the user allowed it.
3. Tell the user in one line: position in the map, source type, link to neighbouring
   sections.
4. Write the section in the manuscript language, following writing-rules.md and the
   profile (mode decides how much placement detail is applied).
5. Self-check before saving: numbers identical to the source and to `continuity.md`;
   terms and symbols uniform; citations follow the source-type policy; budget within
   ±10%; banned phrases absent; every figure/table/equation numbered and cited.
6. Save `paper/sections/NN_<short-name>.md` (NN = map number; title, abstract and
   keywords are `00_front-matter.md`). Overflow goes to
   `paper/sections/S_supplementary.md` with labels (Supplementary Section S1).
7. Update automatically: `paper/continuity.md` (rewrite, do not just append) and
   `paper/figures_sourcing.md` (per figure: number, caption, source output or thesis
   figure, or "redraw" with draw.io XML).
8. Report in Persian: file path, actual word count vs budget, open
   `[Citation needed]` tags, any inconsistency found, and what you need for the next
   section. Wait for approval before the next section.

Write the Abstract last even though it is section 0, unless the user insists.
Revisions: edit the section file, then re-check every later section that uses a
changed number or term and update `continuity.md`.

## Step 4 — Final checks

When all sections are approved, write `paper/final_checks.md` with the outputs listed
in the active workflow file (source map, reference count and quality, reviewer notes,
Yes/No quality check, Main/Supplementary report), then checklists.md A (whole
manuscript) and B (Q1 acceptance, plus the profile's field checks). List every problem
with its file and a proposed fix; do not silently rewrite approved sections.

On request: submission package and journal selection (checklists.md C), response to
reviewers (checklists.md D), Word export.

## Non-negotiable rules

- Never invent numbers, results, figures, references, authors, DOIs, prior findings or
  guideline items. Unknown → ask, or tag `[Citation needed — provide source/search]`.
- Data-based sections (Abstract, Methods, Results, own interpretation, Implications,
  Conclusion) carry no citations except standard metrics, datasets, instruments,
  software, guidelines or foundational components. Literature-based sections cite
  every factual claim about prior work. The novelty paragraph carries no citation.
- The manuscript never mentions local paths, file names or internal project names; in
  the thesis workflow it never mentions the thesis.
- Do not change the user's results or methods; do not overclaim.
- The target journal's author guidelines override structure and length, never honesty.

## Helper skills (suggest or use when useful)

| Need | Skill |
|---|---|
| Find or verify references, DOIs, metadata; format citations | `citation-management`, `paper-search:paper-search` |
| Build the literature base for Section 2 | `literature-review` |
| Final tone pass against AI-like prose (never changes numbers or claims) | `humanizer:humanizer` |
| Read a .docx thesis or export the manuscript to Word | `anthropic-skills:docx` |
| No topic yet | `research-topic-finder` |
| Writing a thesis instead of a paper | `thesis-writer` |

Use searches only with the user's permission and only to find real sources; record
each found source's origin in `continuity.md`.

## Working folder

```
paper/
  00_spec.md
  01_reference_map.md     (LOCKED after approval)
  continuity.md           (updated after every section)
  sections/NN_<name>.md   (one file per section; S_supplementary.md)
  figures_sourcing.md
  final_checks.md
```

Create `paper/` in the user's project folder (ask if unclear). Never overwrite the
user's source files.
