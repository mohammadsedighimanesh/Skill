# Profile — Sports Science and AI

Use for biomechanics, sports medicine, injury prediction, wearable sensors,
performance analytics, rehabilitation and computer-vision studies that develop,
evaluate, compare or externally test ML/DL models on athlete, patient, movement,
physiological, imaging, sensor, video or training-load data, including hybrid studies
that combine prediction with biomechanical interpretation. Shared rules:
writing-rules.md; checklists: checklists.md.

Design principle: one defensible sports-science question; AI is the analytical method,
not the research purpose.

## Before writing (record in `paper/00_spec.md`)

- FINER check; the contribution in one sentence ("This study contributes by …").
- Intended use: screening, diagnosis, prognosis, injury-risk stratification,
  return-to-sport support, technique assessment, workload management, rehabilitation
  monitoring or performance forecasting.
- Unit of analysis and hierarchy: athlete, limb, session, match, trial, stride, image,
  clip, time window.
- Primary outcome, prediction horizon, index time, predictors available at that time,
  primary metric, minimum acceptable performance — fixed before test results are seen.
- Ethics approval and consent before data collection or linkage.

## Field-specific scientific requirements

| Requirement | Minimum expectation |
|---|---|
| Sport construct validity | Target and predictors represent the intended sport, clinical, physiological or biomechanical constructs. |
| Reference-standard quality | Who/what set the label; criteria, assessor expertise, blinding, reliability, label uncertainty. |
| Participant independence | No athlete-level leakage; trials, limbs, frames, windows and sessions grouped by athlete. Participant counts reported separately from observations. |
| Acquisition pipeline | Device, manufacturer, placement, calibration, sampling rate, synchronisation, coordinate system (ISB where relevant), filtering, segmentation, normalisation. |
| Sample size | Participants and events justified against complexity, prevalence, predictors and validation design. |
| Fair comparison | Naive, simple statistical, field/clinical test and modern models under the same split and tuning budget. |
| Discrimination and calibration | Both reported for probabilistic outputs. |
| External relevance | External, temporal, team, sport, device or competition-level evaluation where feasible, distinguished from internal. |
| Uncertainty | CIs or run distributions; paired tests and effect sizes. |
| Interpretability | Features related to sport-science knowledge; post hoc explanations never causal proof. |
| Practical utility and safety | User, threshold, cost of FP/FN, human oversight, workflow, failure consequences. |
| Prediction vs causation | Prediction, diagnosis, prognosis, association, causal inference and mechanism kept distinct. |

## Front matter

Title < 18 words: "[Outcome or task] in [population/sport] using [data modality or
method]: a [development / external evaluation / diagnostic accuracy / prospective]
study". Abstract ~250 words structured; Methods name design, setting, participant count,
outcome, modality, split, models, metrics; Results give denominators, CIs and a
baseline. Keywords 5–7, searchable in PubMed, Scopus, WoS, IEEE Xplore, SPORTDiscus.

## Structure and word budget (main text < 9,000 words)

| Section | Concise mode | Detailed mode (subsections) |
|---|---|---|
| 0 Title, Abstract, Keywords | 300 | |
| 1 Introduction | 950 | 1.1 Context and motivation 350 · 1.2 Problem and gap 250 · 1.3 Objective and contributions 250 · 1.4 Organisation 100 |
| 2 Literature Review | 1,450 | 2.1 Analytical review 900 · 2.2 Research gap 300 · 2.3 Positioning 250 |
| 3 Problem Statement, Materials and Methods | 2,400 | 3.1 Problem and intended use 200 · 3.2 Questions and hypotheses 100 · 3.3 Design, participants, sample size 250 · 3.4 Ethics and governance 100 · 3.5 Measurement protocol and instrumentation 250 · 3.6 Outcome and label quality 200 · 3.7 Preprocessing and features 250 · 3.8 Model development 250 · 3.9 Splitting and leakage prevention 200 · 3.10 Baselines 150 · 3.11 Metrics and formulas 200 · 3.12 Hyperparameters, statistics, reproducibility 250 |
| 4 Results and Discussion | 2,400 | 4.1 Participant flow and characteristics 250 · 4.2 Descriptives and data quality 150 · 4.3 Primary performance 400 · 4.4 Calibration and decision utility 200 · 4.5 Baselines 200 · 4.6 Ablation and interpretation 200 · 4.7 Error analysis 150 · 4.8 Subgroups and fairness 150 · 4.9 Robustness, sensitivity, scalability 150 · 4.10 External or prospective evaluation 150 · 4.11 Discussion 400 |
| 5 Practical, Clinical and Coaching Implications | 700 | 5.1 Users and workflow · 5.2 Thresholds, actions, oversight · 5.3 Feasibility, cost, burden · 5.4 Equity, safety, responsible use |
| 6 Conclusions and Outlook | 700 | 6.1 Integrated conclusion · 6.2 Principal limitation · 6.3 Outlook |
| Total | ≈ 8,900 | |

Subsection budgets sum to the section totals (the source guide's subsection figures
summed to about 2,800 and 3,100; they were scaled down). Overflow goes to the
supplement (Appendix B, D, G).

## Concise mode — key content per section

1. Burden or decision difficulty → consequences of error → data opportunity (only after
   the problem) → gap in sport-science evidence (not only algorithms) → objective and
   contributions (dataset, method, evidence, practical).
2. Evolution of evidence; prospective prediction vs cross-sectional classification
   distinguished; participant-independence, calibration and external testing of prior
   work examined; gap; positioning on question, data/population, design, intended use.
3. Full reproducible protocol from participants to statistics.
4. Prespecified primary metric first, on locked test/external data; then calibration,
   baselines, interpretation, errors, subgroups, robustness, external evaluation,
   discussion.
5. Bounded practical statement: who, which decision, which data, which threshold and
   oversight, what evidence is still needed.
6. Integrated conclusion; principal limitation; next study designs (external
   evaluation across teams/sites/seasons, silent prospective then live evaluation,
   incremental-value multimodal analysis, uncertainty/abstention/OOD detection,
   calibration updating, causal studies of modifiable predictors, reduced-cost sensing).

## Detailed mode — placement

- Figure 1 "Motivation" (1.1): athlete/patient pathway, current assessment, decision
  point, data source, AI-supported output.
- Survey table (2.1): Reference | Population / task | Data | Model | Evaluation (split,
  metrics, external test) | Main limitation / difference; last row "This study".
- Figure "Research framework" (3.1).
- Figure "Participant and observation flow" (3.3): participants, sessions, trials and
  final windows reported separately.
- Table "Measurement system and data sources" (3.5): variable/signal | instrument |
  acquisition setting | unit | reliability/validity (ICC, SEM); outcome/label row with
  inter-rater reliability. Video: cameras, frame rate, resolution, view, calibration,
  occlusion handling, pose-estimation method. Wearables: attachment, range, missing
  packets, drift, synchronisation.
- 3.7: preprocessing in exact order; every data-driven step (imputation, scaling,
  feature selection, augmentation) fitted inside training data only; filters by type,
  order, cut-off and direction; segmentation, window length, overlap. Figure "Data
  acquisition and preprocessing pipeline".
- Algorithm 1 "Model development and evaluation procedure" (3.8).
- Figure "Leakage-safe partitioning" (3.9): athlete/session/time grouping into
  development, tuning, calibration and test sets; nested CV when tuning and estimation
  share limited data; rolling-origin evaluation for longitudinal data.
- Numbered metric equations (3.11): Sensitivity $TP/(TP+FN)$; Specificity
  $TN/(TN+FP)$; $F_1$; MCC; Brier score $\frac{1}{N}\sum(p_i-y_i)^2$;
  RMSE — only those used.
- Table "Hyperparameters and reproducibility" (3.12).
- Results tables in order: participant and dataset characteristics; outcome
  distribution and data quality; main performance (development, internal test,
  temporal, external); comparison with baselines; ablation; error and failure modes;
  subgroup performance; sensitivity/scalability (as needed).
- Results figures: discrimination/agreement (ROC and PR, or predicted-vs-observed and
  Bland–Altman); calibration and decision utility; model interpretation; robustness or
  reduced-sensor figures as needed.
- Report computation time, memory, model size, latency or energy when real-time or
  wearable deployment is claimed.

## Reporting standards (choose by design; check current versions)

| Study type | Guideline |
|---|---|
| Prediction model development/evaluation | TRIPOD+AI (2024) |
| Risk-of-bias audit | PROBAST+AI (2025) |
| AI diagnostic accuracy | STARD-AI (2025) |
| Injury/illness surveillance and epidemiology | IOC consensus 2020 incl. STROBE-SIIS |
| Randomised trial / protocol of an AI intervention | CONSORT-AI / SPIRIT-AI |
| Early live evaluation of AI decision support | DECIDE-AI |
| Musculoskeletal or medical imaging AI | CLAIM 2024 (+ STARD-AI when accuracy is central) |
| General observational study | STROBE |
| Systematic review / meta-analysis | PRISMA 2020 |

## Field-specific Q1 checks (add to checklists.md B)

- One clear sports-science question and intended use?
- Athletes never leaked across sets; participants distinguished from windows/trials?
- Locked test set and, where feasible, external or temporal evaluation?
- Calibration and threshold utility beyond discrimination?
- Practical claims bounded (no injury-prevention or clinical-benefit claim from
  retrospective prediction)?
- Applicable reporting checklist completed and a final risk-of-bias audit done?
