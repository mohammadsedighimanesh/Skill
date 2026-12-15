---
name: novarvand-Article-Structure
description: "نوآروند، مقاله، گام ۲: انتخاب ساختار مقاله و نگارش بخش‌به‌بخش. Shows a separate, complete article structure for each field (engineering; computer science and AI; clinical medicine; medical AI; sports science; management and business; accounting and finance; humanities; social sciences and education; review articles), lets the owner add, remove or change any part, checks it against the target journal, locks it, then writes the paper section by section from the owner's own results. Never fabricates numbers, references or DOIs. Triggers: نوآروند ساختار مقاله، ساختار مقاله، استراکچر مقاله، قالب مقاله، نوشتن مقاله، مقالهٔ Q1، مقاله از نتایج؛ article structure, paper outline, IMRaD, write paper, Q1 paper, paper from results. Not for topics (novarvand-Article-TopicSearch), papers from a thesis (novarvand-Article-Thesiss) or writing a thesis (novarvand-Thesis-Writing)."
---

# Novarvand - Article - Structure

Two jobs: (1) choose, adjust and lock the article structure for the field; (2) write the article on it, one section per turn: real results only, real sources only, natural prose. The owner's own guides are the authority.

Talk to the owner in Persian; section titles of English papers are shown in English with a Persian explanation. Keep messages short; long material goes to files. If the owner wants only the structure, stop after Step 2 and give it as a Word file.

## Show first (Persian, one line)
«نوآروند، مقاله، گام ۲ از ۳: ساختار | قبلی: `novarvand-Article-TopicSearch` | بعدی: `novarvand-Article-Writing` | مقاله از پایان‌نامه: `novarvand-Article-Thesiss`»

## Step 0 - Choose the structure
1. Show the menu in [references/structures.md](references/structures.md) and ask which one. If the topic is known (`topics/03_proposals.md`), recommend one with the reason; the owner decides.
2. Read that single profile and **show the complete structure**: a numbered Persian table with section, subsections, word budget, what goes in it, data-based or literature-based, and its tables, figures and equations.
3. Ask what to change: add, remove, merge, rename, reorder, word budget. After each change show the new table and say if it breaks something reviewers or the reporting guideline expect. The owner's choice wins; note the risk in the spec.
4. Offer to check it online: the target journal's author guidelines (sections, word limit, abstract form, reference style), the current reporting guideline (see `structures.md`) and 2-3 recent papers of the same type in that journal. Report differences and proposed edits with links. Never state a journal limit that was not seen.

## Files to read

| When | Read |
|---|---|
| Always, before writing any section | `references/writing-rules.md` |
| Source is code/results/simulation output | `references/workflow-from-results.md` |
| Source is a thesis | stop and open `novarvand-Article-Thesiss` |
| Choosing the structure | `references/structures.md` |
| After the structure is chosen | exactly one file of `references/profiles/` |
| Creating or updating continuity | `references/continuity-note.md` |
| After each section and at the end | `references/checklists.md` |

Mixed cases: use the structure of the dominant scientific question; borrow single subsections from another only if the owner agrees, and record it in the spec.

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
unclear. If the user has no topic yet, suggest `novarvand-Article-TopicSearch`. If they want a
thesis, not a paper, suggest `novarvand-Thesis-Writing`.

Write `paper/00_spec.md` (all answers, profile, mode, length version, input locations,
the one-sentence contribution, and for empirical studies the fixed primary
outcome/metric/evaluation plan). If `paper/` already exists, read it and resume
instead of starting over.

## Step 2 — Reference map (then lock)

Build `paper/01_reference_map.md` from the structure agreed in Step 0, adapted to the journal's rules:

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

**Before the first section open `novarvand-Article-Writing`.** It settles language, voice and sources, and adds the
evidence, reference and style checks to every section below.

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
| Language, voice, real sources, repetition | `novarvand-Article-Writing` |
| No topic yet | `novarvand-Article-TopicSearch` |
| The paper comes from a thesis | `novarvand-Article-Thesiss` |
| Writing a thesis instead of a paper | `novarvand-Thesis-Writing` |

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
