# Profile — Business, Management, Accounting and Finance

Use for empirical management, strategy, organisation, marketing, accounting, finance
and economics-style papers: archival/econometric, survey (regression, SEM, PLS-SEM,
multilevel), qualitative/case, mixed methods, and studies that use AI/ML or text mining
to build variables or make predictions. If the core is an optimisation/OR model, use
engineering.md for Section 3. Shared rules: writing-rules.md; checklists: checklists.md.

Markers: **[ML]** only when an ML/AI model is used; **[ECON]** archival/econometric;
**[SURVEY]** survey-based; **[QUAL]** qualitative/case study.

## Field-specific scientific requirements

- Theory: the study is anchored in an economic, financial, behavioural or
  organisational theory; quantitative studies are hypothesis-driven with testable,
  directional hypotheses (H1, H2, …); qualitative/conceptual studies develop
  propositions.
- Identification and endogeneity [ECON]: state the identification strategy (fixed
  effects, IV, DiD, RDD, PSM/matching, natural experiment) and the endogeneity threats
  it addresses (omitted variables, reverse causality, selection, measurement error).
  Without credible identification, use associational language only.
- Variable measurement: operational definitions of dependent, independent, moderating,
  mediating and control variables with units, sources and timing; proxies shown to
  measure the intended construct (no reverse mapping).
- Measurement reliability and validity: [SURVEY] reliability (α, CR), convergent and
  discriminant validity (AVE, HTMT/Fornell–Larcker), common-method-bias procedures;
  AI/text-mined variables: validation against human coding or established measures.
- Economic significance: interpret magnitude in economically meaningful units in
  addition to statistical significance.
- Inference: standard errors clustered at the appropriate level; fixed-effects
  structure stated (firm, year, industry, country).
- Data governance: sources (e.g. WRDS, CRSP, Compustat, Refinitiv, Orbis, survey
  panel), sample period, sample-construction filters, cleaning, winsorisation.
- Robustness: alternative measures, alternative specifications, subsamples and
  endogeneity tests.
- Prediction [ML]: out-of-sample and out-of-time evaluation with no look-ahead bias or
  future-information leakage; economic evaluation of predictions (e.g. portfolio
  returns, cost savings), not only statistical metrics.
- [QUAL] case selection logic, coding process, triangulation, trustworthiness
  (credibility, transferability, dependability), reflexivity where relevant.

## Front matter

- Title 12–18 words (some journals cap at 15; follow the journal).
- Abstract: 200–250 words. Emerald-style journals: structured as Purpose;
  Design/methodology/approach; Findings; Research limitations/implications; Practical
  implications; Originality/value. Top finance journals: 100–150 words.
- Keywords 4–6 (theory, phenomenon, method, context, outcome). Accounting/finance and
  economics: add 2–5 JEL codes.

## Structure and word budget

Standard version (main text < 9,000 words):

| Section | Concise mode | Detailed mode (subsections) |
|---|---|---|
| 0 Title, Abstract, Keywords (+JEL) | 300 | see Front matter |
| 1 Introduction | 950 | 1.1 Context and relevance 300 · 1.2 Problem and gap 200 · 1.3 Research question, data and method in brief 150 · 1.4 Main findings 100 · 1.5 Contributions (theoretical, empirical, practical) 150 · 1.6 Organisation 50 |
| 2 Literature Review, Theory and Hypotheses | 1,600 | 2.1 Theoretical background 350 · 2.2 Analytical review of empirical studies 550 · 2.3 Research gap 250 · 2.4 Conceptual framework and hypotheses/propositions 450 |
| 3 Research Design, Data and Methods | 2,200 | 3.1 Research design and setting 200 · 3.2 Data and sample 400 · 3.3 Variable measurement 450 · 3.4 Empirical model and identification 550 · 3.5 Estimation, inference and robustness plan 300 · 3.6 [ML] model development and validation 300 (else to 3.4/3.5) |
| 4 Results and Discussion | 2,500 | 4.1 Descriptive statistics and correlations 300 · 4.2 [SURVEY] measurement model 200 (else to 4.3) · 4.3 Main results and hypothesis tests 600 · 4.4 Economic significance 150 · 4.5 Robustness and endogeneity tests 400 · 4.6 Heterogeneity and mechanism analyses 300 · 4.7 [ML] predictive performance and interpretation 150 · 4.8 Discussion 400 |
| 5 Theoretical, Managerial and Policy Implications | 700 | 5.1 Theoretical implications · 5.2 Implications for managers, investors, auditors, standard-setters, regulators · 5.3 Boundary conditions |
| 6 Conclusions and Outlook | 650 | answer to the research question; contribution; main limitation; future research; non-clichéd closing sentence |
| Total | ≈ 8,900 | |

Extended version (only when the target journal allows longer papers):
Accounting & Finance main text 9,000–11,500 words (Introduction 1,000–1,300; Literature
and hypotheses 1,800–2,500; Methods 1,800–2,400; Results 2,200–3,000; Discussion
800–1,200; Conclusion 500–700), 6–9 tables, 0–3 figures. Business & Management main text
8,900–13,100 (Introduction 1,000–1,400; Literature, theory and hypotheses 2,500–3,500;
Methods 1,800–2,700; Results 2,000–3,000; Discussion and implications 1,200–1,800;
Conclusion 400–700), 5–8 tables, 1–3 figures. Map these onto the six sections above.

## Concise mode — key content per section

1. Managerial/economic relevance → problem → theoretical and empirical gap → question →
   data and method in one or two sentences → main findings → contributions.
2. Theory first, then an evolution narrative of empirical evidence, explicit gap,
   conceptual model, hypotheses.
3. Design, data, sample construction, variable definitions, model specification,
   identification, inference.
4. Descriptives → main results → economic magnitude → robustness/endogeneity →
   heterogeneity/mechanism → discussion against prior literature.
5. Who should decide what differently, under which conditions.
6. Integrated answer to the question, limitation, specific future research.

## Detailed mode — placement

**Section 1** — Figure "Context/motivation" (trend or importance of the economic or
organisational phenomenon), optional.

**Section 2** — Review table after 2.2; columns: Reference | Theory | Context and sample
| Data and period | Method / identification | Key finding | Limitation or difference
from this study; last row "This study". Figure "Conceptual model" in 2.4. Hypotheses
in the form "H1: X is positively/negatively associated with Y"; moderation
"H2: M strengthens/weakens the X–Y relationship"; mediation "H3: Me mediates X–Y";
[QUAL] "Proposition 1: [condition] shapes [outcome] through [mechanism]".

**3.1** Figure "Research framework / identification design" (e.g. DiD timeline, event
window, model architecture [ML]) as draw.io XML.
**3.2** Figure "Sample construction" (population → filters → final sample with
observations removed at each step) and table "Sample selection"; [SURVEY] table
"Sample characteristics"; [QUAL] table "Data sources and collection".
**3.3** Table "Variable definitions" (name, definition, measurement, source; [SURVEY]
items and scales; [ML] construction of AI/text-based variables).
**3.4** Numbered equations for the baseline specification, e.g.
$$Y_{it}=\alpha+\beta X_{it}+\gamma' Z_{it}+\mu_i+\tau_t+\varepsilon_{it}\quad(1)$$
plus moderation/mediation or identification equations (DiD, IV first stage).
Notation defined once; an assumptions list only when a formal model needs it.
**3.5** Estimation method, fixed effects, clustering, software; planned robustness.
**3.6 [ML]** baselines (OLS, logit, panel, simple ML), out-of-time split, metrics with
formulas, hyperparameter table (value, search range, selection method), economic
evaluation of predictions.
**[QUAL]** replaces 3.3–3.6 with case selection, interview/archival protocol, coding
process (first-order codes → second-order themes → aggregate dimensions),
triangulation and trustworthiness.

**4.1** Table "Descriptive statistics" and table "Correlation matrix".
**4.2 [SURVEY]** table "Reliability and validity".
**4.3** Table "Main regression results" (coefficients, SEs, FE, N, R²); state
acceptance/rejection of each hypothesis with effect sizes; figure of main effects with
CIs optional.
**4.4** Economic magnitude (e.g. one-SD change in X → change in Y in money or %).
**4.5** Table "Robustness tests" (alternative measures, specifications, subsamples,
time windows) and table "Endogeneity tests". Choose analyses for relevance; do not
force a fixed number.
**4.6** Table "Additional / mechanism / cross-sectional analyses".
**4.7 [ML]** table of predictive performance vs baselines; feature importance with
stability; never present importance as causal.
**[QUAL]** findings organised by themes/mechanisms with representative quotes, data
structure figure, final process/theoretical model figure, emergent propositions.
**4.8** Discussion: interpretation, comparison with prior studies (citations allowed
here), limitations of interpretation.

## Reporting and reproducibility

Follow the journal's data and code policy (replication package, electronic companion).
[SURVEY] report the full instrument in the supplement. [QUAL] report the interview
protocol and coding tree in the supplement. STROBE when the design is observational
on individuals.

## Reference balance (targets from writing-rules.md)

Accounting & Finance: seminal theory 10–20%, core empirical 35–45%, last five years
25–35%, methodological 5–10%, institutional/regulatory 5–10%.
Business & Management: foundational theory 15–25%, core empirical 30–40%, last five
years 25–35%, methodological 5–10%, contextual/industry/policy 5–10%.

## Field-specific Q1 checks (add to checklists.md B)

- Is the work theory-driven with testable hypotheses or propositions?
- Is endogeneity addressed with a credible identification strategy?
- Is economic, not only statistical, significance interpreted?
- Do proxies validly measure the constructs; are constructed variables validated?
- [ML] Is out-of-sample/out-of-time validation free of look-ahead bias?
- Are robustness tests and alternative specifications reported?
