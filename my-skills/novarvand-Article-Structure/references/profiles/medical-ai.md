# Profile — Medical AI / clinical data mining

Use for studies that develop, evaluate, compare or externally test ML/DL or regression
models on patient data: EHR, imaging, physiological signals, laboratory, omics, text.
Rebuilt on the pattern of the sports-science profile; the optimisation-style
"objective function / constraints / managerial insights" structure is not used.
Athlete/performance data → sports-science-ai. Shared rules: writing-rules.md;
checklists: checklists.md.

Design principle: the paper answers one defensible clinical question; AI is the
method, not the purpose. Every modelling choice is justified by the clinical problem.

## Field-specific scientific requirements

- Intended use: screening, diagnosis, prognosis, risk stratification, triage,
  monitoring or treatment-response prediction; the user and the decision point in the
  patient pathway are defined.
- Ethics and privacy: ethics committee/IRB name and approval number, informed consent
  or a valid waiver, de-identification, data governance consistent with GDPR/HIPAA or
  the local law.
- Reference standard and label quality: who/what established the label, criteria,
  assessor expertise, blinding to predictors and AI output, inter-/intra-rater
  reliability (κ, ICC), disagreement resolution; no incorporation bias.
- Unit of analysis and leakage: patient-level (or site/time-level) splitting;
  repeated encounters, images, slices or signal windows of one patient never cross
  sets; all predictors precede the index time.
- Sample size justified against outcome prevalence, candidate predictors, model
  complexity and expected optimism (not only "10 events per variable").
- Acquisition transparency: imaging protocol, scanner/device, reconstruction; for
  signals: filter type/order/cut-off per channel, synchronisation/phase alignment;
  coordinate systems and standards (e.g. ISB) when movement data are used.
- Fair comparison: clinical scores or current practice, simple statistical models and
  modern models under identical data, splits and tuning budget.
- Discrimination and calibration: AUROC with AUPRC for imbalanced outcomes,
  calibration slope/intercept, Brier score; clinical utility by decision-curve
  analysis or explicit false-positive/false-negative consequences.
- External evaluation on an independent cohort/centre/time where feasible; internal
  vs external clearly distinguished; say "evaluated", not permanently "validated".
- Subgroups and fairness: performance and calibration by sex, age, ethnicity, site,
  device where samples allow, with intervals; exploratory labels when underpowered.
- Clinical utility vs cost: advantage over existing manual assessment in cost, time
  and accuracy; human oversight and failure consequences.

## Front matter

Title ≤ 18 words, pattern: "[Task/outcome] in [population] using [data/method]: a
[development / external evaluation / diagnostic accuracy / prospective] study". Abstract
~250 words, structured; follow the abstract checklist of the applicable guideline
(e.g. TRIPOD+AI for Abstracts). Keywords 5–7 in MeSH-compatible terms.

## Structure and word budget (main text < 9,000 words)

| Section | Concise mode | Detailed mode (subsections) |
|---|---|---|
| 0 Title, Abstract, Keywords | 300 | |
| 1 Introduction | 950 | 1.1 Clinical context and burden 350 · 1.2 Problem and gap 250 · 1.3 Objective and contributions 250 · 1.4 Organisation 100 |
| 2 Literature Review | 1,450 | 2.1 Analytical review 900 · 2.2 Research gap 300 · 2.3 Positioning 250 |
| 3 Materials and Methods | 2,400 | 3.1 Problem statement and intended use 200 · 3.2 Study design, setting, data source 200 · 3.3 Participants, eligibility, sample size 250 · 3.4 Ethics, consent, privacy 150 · 3.5 Outcome and reference standard 200 · 3.6 Predictors, acquisition and preprocessing 300 · 3.7 Model development 250 · 3.8 Data splitting and leakage prevention 250 · 3.9 Baselines and evaluation metrics 300 · 3.10 Statistical analysis and reproducibility 300 |
| 4 Results and Discussion | 2,400 | 4.1 Participant flow and characteristics 300 · 4.2 Primary performance 400 · 4.3 Calibration and clinical utility 250 · 4.4 Comparison with baselines 250 · 4.5 Ablation and interpretability 200 · 4.6 Error analysis 150 · 4.7 Subgroups and fairness 150 · 4.8 Robustness and sensitivity 150 · 4.9 External or prospective evaluation 150 · 4.10 Discussion 400 |
| 5 Clinical Implications | 700 | 5.1 Users and workflow · 5.2 Thresholds, actions, oversight · 5.3 Feasibility and cost · 5.4 Equity, safety, responsible use |
| 6 Conclusions and Outlook | 700 | 6.1 Integrated conclusion · 6.2 Principal limitation · 6.3 Outlook |
| Total | ≈ 8,900 | |

## Concise mode — key content per section

1. Clinical burden and the difficult decision → limits of current evidence (weak
   reference standards, single centre, leakage, no calibration, no external test) →
   objective and measurable contributions.
2. Evolution of evidence; for each core study: population, design, N, modality,
   reference standard, split, model, metric, limitation; explicit gap; positioning
   (development, internal evaluation, external evaluation, diagnostic accuracy, trial).
3. Design, participants, ethics, outcome, data, preprocessing within training folds,
   model, patient-level split, baselines, metrics, statistics.
4. Flow → primary metric on locked test/external data with CIs → calibration and
   utility → baselines → interpretation → errors → subgroups → robustness → discussion.
5. Bounded statement of who may use the model, for which decision, on which data, under
   which threshold and oversight, and what evidence is still required.
6. Integrated conclusion, principal limitation, next study design.

## Detailed mode — placement

- Figure "Clinical context" (1.1): patient pathway, current assessment, decision point,
  data source, proposed AI output.
- Survey table (2.1): Reference | Population / task | Data modality | Model |
  Evaluation (split, metrics, external test) | Main limitation / difference; last row
  "This study".
- Figure "Study framework" (3.1): population, predictors at index time, reference
  outcome, model, evaluation, intended decision.
- Figure "Participant flow" (3.3), STARD/CONSORT style: screened, eligible, excluded,
  analysed; patients separately from encounters/images/windows; split per set.
- Table "Data sources and measurement" (3.6): variable/signal, source/device,
  acquisition settings, unit, reliability.
- Figure "Preprocessing pipeline" (3.6): raw data → quality control → preprocessing →
  features → patient-level split → model input.
- Algorithm 1 (3.7): patient-level split, nested tuning, preprocessing inside folds,
  training, calibration, locked test evaluation, uncertainty estimation.
- Figure "Leakage-safe partitioning" (3.8).
- Metric equations (3.9), numbered: sensitivity, specificity, PPV/NPV, F1, MCC as used;
  Brier score; net benefit $$NB=\frac{TP}{N}-\frac{FP}{N}\cdot\frac{p_t}{1-p_t}$$.
- Table "Hyperparameters and reproducibility" (3.10): component, search space, selected
  value, selection method, seeds/runs/versions.
- Table "Patient characteristics" by set and outcome (4.1); table "Outcome distribution
  and data quality".
- Table "Main performance" by development/internal/temporal/external set with CIs and
  threshold (4.2); figure ROC + precision–recall (or agreement/Bland–Altman for
  continuous outcomes).
- Figure "Calibration and decision curve" (4.3).
- Table "Comparison with baselines" with absolute differences and CIs (4.4).
- Table "Ablation" and figure "Interpretation" (SHAP, saliency, attention) with stability
  across resamples (4.5); no causal reading.
- Table "Error and failure modes" (4.6); table "Subgroup performance" (4.7).
- Robustness (4.8) chosen for relevance: alternative outcome definitions, thresholds,
  calibration methods, seeds, splits, prevalence shift, device/site shift; supplement
  for the rest.
- External/prospective (4.9): evaluate the locked model first; report any recalibration
  or updating separately; for live use report workflow, overrides, failures, safety
  events.

## Reporting standards (choose by design; several may apply; check current versions)

| Study type | Guideline |
|---|---|
| Prediction model development or evaluation | TRIPOD+AI (2024) |
| Risk-of-bias audit of prediction models | PROBAST+AI (2025) |
| Diagnostic accuracy of AI | STARD-AI (2025) |
| Medical imaging AI | CLAIM (2024 update), plus STARD-AI if accuracy is central |
| Randomised trial of an AI intervention / its protocol | CONSORT-AI / SPIRIT-AI |
| Early live clinical evaluation of AI decision support | DECIDE-AI |
| Observational cohort, case–control, cross-sectional | STROBE |
| Systematic review / meta-analysis | PRISMA 2020 (the six-section structure does not apply unchanged) |

## Field-specific Q1 checks (add to checklists.md B)

- Is the label/reference standard reliable (κ/ICC) and free of incorporation bias?
- Was splitting done at patient level with preprocessing fitted on training data only?
- Is there external (independent cohort/centre/time) evaluation, correctly named?
- Are calibration and clinical utility (decision curve) reported, not only AUROC?
- Are ethics approval, consent and de-identification reported?
- Is the applicable reporting checklist completed and a risk-of-bias audit done?
- Are clinical-benefit claims avoided unless prospective evidence exists?
