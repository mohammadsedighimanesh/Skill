# Shared writing rules (all profiles, all sections)

These rules apply to every profile and every section. Profiles add field-specific
requirements only; they never repeat or weaken these rules. The target journal's
author guidelines override structure, length and format, never honesty rules.

## 1. Honesty rules (non-negotiable)

1. Every number, table, figure, equation result and statistical claim comes from the
   user's real executed outputs (code, logs, result tables, thesis). Never invent,
   interpolate, round differently or "fill in" a value. If data are missing, say so in
   the text to the user and stop that part; do not write placeholder results.
2. Never invent a reference, author, year, journal, DOI, finding of a prior study, or
   a reporting-guideline item. Unverified claims get the tag
   `[Citation needed — provide source/search]` (thesis workflow:
   `[Citation needed — from thesis / provide source / search]`).
3. Keep research question, primary outcome, primary metric and evaluation plan as fixed
   in the protocol/spec; do not reshape the story after seeing results. Post hoc
   analyses are labelled post hoc.
4. Do not claim more than the evidence supports: no causality from association, no
   clinical/managerial benefit from retrospective accuracy, no "validated" without
   naming the population and type of evaluation, no SOTA claim from cross-paper numbers
   on different data.
5. The manuscript never mentions local files, drive paths, notebook or simulation file
   names, folder structures or internal project data names. Describe methods in
   platform-independent scientific language.
6. Do not change the user's results, methods or analyses while rewriting. Report
   absolute values before relative (%) improvements, and name the comparator.

## 2. Two source types and the citation policy

Every section in the reference map is tagged as one of:

| Type | Typical sections | Source | Citations |
|---|---|---|---|
| Literature-based | Introduction (context, gap), Literature Review / Related Work, comparative part of the Discussion, theory/hypothesis development | user's paper list, thesis references, searches the user allowed | Required. Every factual claim about the field or prior work is tied to a real, traceable source. |
| Data-based (own work) | Abstract, Methods / problem formulation / solution approach, Results, interpretation of own results, Implications, Conclusion | user's code, settings, results, thesis chapters | Written without citations. Exceptions only for a standard metric, public dataset, established instrument, software, reporting guideline, or foundational component the method uses. |

Further rules:
- The paragraph that states the paper's own idea and novelty carries no citations.
- Citations sit naturally inside the argument, not mechanically after every sentence.
- References are real and findable in Google Scholar / Scopus / Web of Science /
  PubMed; prefer Q1 journals and leading conferences, mostly from the last five years,
  plus the foundational works and consensus statements the method needs.
- Include the DOI for every reference that has one, checked against the publisher or
  Crossref/OpenAlex. Never construct a DOI.
- Citation style follows the spec (IEEE, APA, Harvard, Vancouver, Chicago or the
  journal's own).

### Reference-count rule (the only place this rule is stated)

- Hard floor for any research article: 20 verified references.
- Full-length Q1 research article: target 40–60 unless the profile sets another target.
- Profile targets: Computer Science & AI 40–80 (conference version 25–50);
  Accounting & Finance 60–100 (compact 50–70); Business & Management 70–120
  (compact 40–60); Engineering, Medical AI, Sports Science AI 40–60.
- Short formats (letter, short communication, conference paper): floor 20, target as
  the venue allows.
- A journal cap on references overrides the target, never the floor of 20.

## 3. Style and avoidance of AI signatures

- Natural, varied, human academic prose; connected paragraphs with a logical flow.
  No dry thematic lists, no decorative bullet lists, no micro-headings unless the
  reference map requires them.
- No repeated text or equations across sections. Introduction expands the Abstract,
  never copies it; Discussion builds meaning, never re-lists Results numbers;
  Conclusion never copies Abstract or Introduction.
- Open sections with an analytical statement about the real problem, not an
  encyclopedic definition.
- No exaggeration, no internal contradiction. Contributions are specific and
  measurable.
- Write method sections the way the expert who designed the method would explain it.

### Banned phrases and patterns (English manuscripts)

- Openings: "In today's world…", "With the rapid growth of…", "In recent years, … has
  attracted increasing attention".
- Connectors used as filler: "It is important to note that", "Furthermore",
  "Moreover", "In addition" (sentence-initial filler).
- Decorative adjectives/verbs: "robust", "comprehensive", "leverage" when not
  technically meant (a reported robustness analysis is fine); also "delve", "pivotal",
  "plays a crucial role", "a testament to", "in the realm of", "shed light on".
- Literature openers: "One line of research…", "Another category…", "In the area of…".
- Unsupported counts: "approximately thirty studies", "about ten core works".
- Vague claims: "we propose a novel approach", "more research is needed",
  "few studies have used AI", "this can help managers improve efficiency",
  "the model can help coaches".
- Closings: "In conclusion, this study has shown that…", "future work can extend this
  method".

Persian manuscripts: avoid the equivalent fillers (sentence-initial «همچنین»،
«علاوه بر این»، «شایان ذکر است که»، «لازم به ذکر است»، «در دنیای امروز»،
«با رشد روزافزون») and the same vague claims.

## 4. Section-level rules (from the initial prompt; apply in every profile)

**Introduction.** Order: concise context and importance → unresolved core challenge →
limitations of existing approaches (brief, analytical, minimal citations) → the idea
and novelty (direct, no citations) → specific, measurable contributions (prose or a
short meaningful list) → one short paragraph on paper structure (no results, no
repeated contributions).

**Literature Review.**
- No search-methodology paragraph (databases, keywords, time window,
  inclusion/exclusion, paper counts) unless the article is a systematic/scoping review.
- Narrate the scientific evolution: original problem → solutions that emerged → why
  they remained insufficient → where the gap is. Do not organise as a static thematic
  catalogue; group studies only when the grouping advances the argument.
- No unsupported numerical claims about the literature. Plan to analyse about 10–15
  core studies in depth, but never state a count in the text.
- Position the present work early and directly.
- Research Gap is its own explicit subsection: precise and technical, names the
  closest prior work and how this study goes beyond it; citations only for limitations
  of existing work.
- Review table: introduced and cited by number; comparative columns (method,
  data/context, evaluation, limitation, difference from this study), last row
  "This study"; followed by an analytical synthesis that leads to the gap. Do not
  compare headline metrics across incompatible datasets as if comparable.

**Problem statement / Methods.** Define inputs, outputs, objective, constraints or
outcome in words before any formula. Assumptions listed, each with a realistic
rationale. Notation complete; one meaning per symbol. Method explained step by step.

**Results.** Only real results; every figure/table cited and interpreted (what it shows,
why it matters); baseline comparisons quantitative and on identical data.

**Sensitivity / robustness.** State which parameters or choices were examined and why;
interpret effects analytically; conclude on stability from real data.

**Discussion.** Explain why the method performed better or worse, patterns, link to the
gap and to the contributions, honest limitations; separate findings, plausible
mechanisms and speculation.

**Implications.** Concrete: which decision, by whom, under which conditions, with what
expected effect, derived from the actual results.

**Conclusions and Outlook.** Integrated prose (not a numbered or bulleted list):
problem, method, main real findings, main limitation; no citations, no new material;
outlook names concrete next study designs or technical directions.

## 5. Figures, tables, equations, pseudocode

- Number figures, tables, equations and algorithms sequentially in order of first
  appearance. The profile names (e.g. "survey table") describe placement; numbers are
  assigned in the reference map.
- Each figure/table: number, self-contained caption, in-text citation, analytical
  interpretation. Figures answer a question; they do not decorate.
- Data figures are built only from the user's real outputs. Conceptual diagrams
  (framework, pipeline, schematic) are drafted as draw.io-compatible XML (mxGraph) when
  the user needs a new drawing. Every figure is logged in `paper/figures_sourcing.md`.
- Readable labels, consistent units, colour-blind-safe palettes, uncertainty shown
  where relevant, no cropping or smoothing that exaggerates differences.
- Equations displayed outside running text, numbered, in LaTeX (`$$...$$`), explained
  before or after, and cited by number. Symbols match the notation list.
- Pseudocode numbered (Algorithm 1, …) with inputs, outputs, steps and stopping rule,
  and cited in the text.
- Consistent denominators, units and metric definitions across abstract, text, tables,
  figures and supplement.

## 6. Front matter defaults (profiles may override)

- Title: precise and searchable, ≤ 15 words by default; names the task/domain and the
  method or study type; no unqualified "novel", "accurate", "intelligent", "robust".
- Abstract: ~250 words, structured (Background/Problem, Objective, Methods, Results with
  real numbers and comparator, Conclusion). No citations, no claim absent from the
  body. State whether results are cross-validated, internal test, temporal or external.
- Keywords: 5–7, combining domain, method and task, in standard indexed terminology.

## 7. Main manuscript vs Supplementary Material

Move overflow detail to the supplement; never delete important content, only move it,
and cite every supplement item from the main text ("Supplementary Section S1",
"Table S1"). Do not duplicate text between main and supplement. Typical appendices:
A technical background and preliminaries; B full implementation/acquisition details
and complete parameters; C extended literature table (15–25 studies); D additional
sensitivity/robustness/scenario analyses; E data dictionary, variable construction,
sample construction; F derivations and proofs; G supplementary figures, tables,
qualitative examples, failure cases; H reproducibility package (repository,
environment, data-access instructions, configuration, model/data cards).

## 8. Back matter

Ethics approval and consent (when human/animal data), Author Contributions, Funding,
Competing Interests, Data Availability, Code Availability, Acknowledgments, and a
Generative-AI use statement when the journal requires it. Place them where the journal
requires (usually after the Conclusion, before References).
