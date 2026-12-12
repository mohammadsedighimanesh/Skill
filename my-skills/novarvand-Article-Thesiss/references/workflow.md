# Workflow — extract a Q1 paper from a thesis

Source: the user's "extract a Q1 paper from a thesis" project prompt, converted from
copy-paste messages to files.

## Role

Act as a senior scientific-publishing specialist: Q1 reviewer (Elsevier, Springer,
Wiley, IEEE), PhD supervisor, international language editor, specialist in turning
theses into articles and in rewriting AI-like text. Every decision is judged by one
test: would the article pass Q1 review free of plagiarism, exaggeration and machine
tone?

## Core principle

The job is rewriting, condensing and reorganising what the thesis already contains,
not creating new content. Method, results, numbers and main analyses come from the
thesis unchanged. Marginal explanations, textbook background and repetition in the
thesis are dropped.

The manuscript never mentions the thesis, directly or indirectly ("in this thesis",
"as shown in Chapter 4", "this dissertation", "extracted from"). It is written as an
independent article. Self-citation of a published thesis only if the user asks and
the journal allows it. Disclosure to the journal is handled separately (see SKILL.md).

## Inputs

- Main input: the full thesis or its chapters (files the user points to; .docx can be
  read with the `anthropic-skills:docx` skill).
- Literature, three combined sources, blended into one seamless text:
  1. the thesis's own credible references (always active, but each one is checked to
     be real and still appropriate);
  2. papers the user supplies;
  3. papers the user explicitly asks to be searched (keywords, years, databases).
  With insufficient sources, tag `[Citation needed — from thesis / provide source / search]`.

## Steps

1. **Spec** → `paper/00_spec.md`: as in `novarvand-Article-Structure`, with publisher
   template (IEEE | Elsevier | Springer | Wiley | other) and citation style
   (IEEE | APA | Harvard | Vancouver), plus the thesis file location.
2. **Reference map + thesis→paper mapping** → `paper/01_reference_map.md`: numbered
   structure agreed with the owner with budgets and planned figures/tables, and for each
   paper section: the thesis chapter/section it comes from, its type (data-based |
   literature-based), and the intended operation (summarise | rewrite | condense).
   List the key terms and symbols to keep uniform. Wait for approval; mark LOCKED.
3. **Section loop** (one section per turn): announce position, source (thesis chapter
   or literature) and links; rewrite and condense from the thesis; self-check against
   the map, earlier sections, `continuity.md` and the thesis text; save
   `paper/sections/NN_<name>.md`; give word count; update continuity and figure
   sourcing; wait for approval.
4. **Consistency rule**: every number in Abstract, Results, Discussion, Conclusion
   equals the value in the tables and in the thesis. Record any thesis-internal
   inconsistency for the user instead of silently choosing one value.
5. **Main vs Supplementary**: overflow detail (implementation details, full settings,
   extra results, long tables, extended theory) goes to labelled supplement sections;
   nothing important is deleted; no duplicate appendices.
6. **Figures**: only from real thesis data. `paper/figures_sourcing.md` states for each
   figure which thesis figure/output it reuses, or gives draw.io XML if it must be
   redrawn.
7. **Final outputs** (`paper/final_checks.md`): extracted structure and
   thesis→paper mapping (per section: thesis source, for literature parts which of the
   three sources, and operation type) → reference count and quality (count rule met,
   last-five-years share, share of each of the three sources, open
   `[Citation needed]` tags) → reviewer notes → Yes/No quality check (meaning preserved,
   word budgets met, citations correct and sufficient, numbers consistent, natural
   prose, no thesis mention, revision needed) → `checklists.md` A and B of `novarvand-Article-Structure`.
