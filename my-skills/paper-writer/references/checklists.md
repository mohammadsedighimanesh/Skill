# Checklists (shared by all profiles)

Run A after every section (light) and in full before submission. Run B with the
field-specific Q1 checks listed in the active profile. C and D are used on request.

## A. Final whole-manuscript review

| Check | Required status |
|---|---|
| Local references | No local files, drive paths, notebook/simulation file names, internal folder names. |
| Real results | Every number traces to the user's outputs; no invented, interpolated or placeholder values. |
| Number consistency | Each key number is identical in Abstract, Results, tables, Discussion, Conclusion and `paper/continuity.md`. |
| Claims vs evidence | Introduction promises nothing the results do not support; no SOTA, causal or practical-benefit claim beyond the evidence. |
| Text structure | No section is a dry thematic catalogue or decorative list; transitions are smooth. |
| References | Real, findable, inserted naturally; count meets the rule in writing-rules.md; DOIs verified; no `[Citation needed]` left (or listed for the user). |
| Own work | Data-based sections carry no citations beyond the allowed exceptions. |
| Figures/tables | All numbered in order, captioned, cited and interpreted; all logged in `paper/figures_sourcing.md`. |
| Equations/algorithms | All numbered, in LaTeX, symbols match the notation, cited in text. |
| Terminology | Terms, symbols and method-component names are uniform throughout. |
| Word budget | Each section within ±10% of the reference map; total within the journal limit. |
| Tone | Natural, human, consistent; no banned phrases (writing-rules.md §3). |
| Supplement | Every supplement item is cited from the main text; nothing important deleted; no duplication. |
| Thesis workflow only | No direct or indirect mention of the thesis in the manuscript. |

## B. Q1 acceptance checklist (generic rows; add the profile's field checks)

| Criterion | Control question |
|---|---|
| Novelty and gap | Is the gap explicit and technical, and is the novelty defensible against the closest prior work? |
| Design validity | Does the design fit the question (optimisation, prediction, diagnosis, association, causal identification, intervention)? |
| Reproducibility | Are method, data, parameters, seeds, runs, software versions and environment documented so another group could reproduce the work? |
| Verification and validation | Is implementation correctness shown (unit/boundary tests, control instance, reference solution) and is validation in-sample vs out-of-sample/external clearly separated? |
| Benchmark | Are comparisons with baselines/SOTA fair, quantitative and on identical data, splits and tuning budgets? |
| Uncertainty | Are confidence intervals or SDs over repeated runs/resamples reported, with suitable tests and effect sizes? |
| Robustness | Are sensitivity/robustness analyses chosen for relevance and interpreted? |
| Reporting standard | Is the applicable reporting checklist completed (profile lists the options)? |
| Presentation | Are all figures/tables/equations numbered, cited and analysed; is the prose free of AI signatures? |

## C. Journal selection and submission package

Journal selection:
- Match Aims & Scope to the dominant contribution; read several recent issues for
  accepted designs, sample sizes and evaluation expectations.
- Check indexing and quartile (JCR/Scopus), Impact Factor/CiteScore, review time,
  acceptance rate, APC/open access, data/code policy, COPE membership; avoid predatory
  journals.
- Read the author guidelines before final drafting; align headings, word limit,
  abstract format, reference style, figure/table format and reporting checklist.

Submission package:
- Cover letter: problem, exact novelty, principal evidence, fit with scope,
  originality and no simultaneous submission, reporting guideline used, suggested
  reviewers if requested.
- Highlights: 3–5 short evidence-based statements.
- Graphical abstract if required: one clear pathway from data/problem to method to
  result/decision.
- Completed reporting checklist with page/line locations when requested.
- Declarations (writing-rules.md §8).
- Final quality control: similarity check and overlap reduction; professional language
  editing; figure resolution (dpi), readable labels, consistent units,
  self-contained captions.

## D. Response to reviewers

1. Extract and number every comment; classify (methodological, measurement/data,
   modelling, statistics, results, interpretation, writing/presentation, request for
   additional data); separate major from minor.
2. Respond point by point: quote the comment → scientific, respectful answer → what
   changed → page and line numbers.
3. For new analyses state whether they were prespecified or post hoc.
4. Do not answer concerns about leakage, weak reference standards, endogeneity or
   missing external evaluation by rewording only; perform the methodological fix where
   feasible, or state the limitation honestly.
5. Disagree with evidence and respect, never with a bare rejection.
6. Deliver: marked-up manuscript (track changes/highlight), clean manuscript, revised
   supplement, updated reporting checklist, revised cover letter summarising the main
   changes.
