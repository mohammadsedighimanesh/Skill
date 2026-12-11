# Profile — Computer Science and Artificial Intelligence

Use for papers whose main contribution is a model, algorithm, system, benchmark or
empirical study in ML, DL, NLP, computer vision, recommender systems, cybersecurity,
federated or reinforcement learning, for journals and conferences. Clinical or athlete
applications where the domain question dominates → medical-ai or sports-science-ai.
Shared rules: writing-rules.md; checklists: checklists.md.

The six-section frame follows the user's CS structure, which merges Related Work with
Problem Formulation's role and Method with Experimental Setup.

## Field-specific scientific requirements

- Problem formulation: task, inputs, outputs, notation, assumptions and objective
  (loss or optimisation target) defined formally before the method.
- Fair evaluation: identical data splits, preprocessing and tuning budget for all
  methods; baselines include classical, strong recent and closest related methods;
  reproduce baselines when possible instead of copying numbers from papers; when copied,
  say so and only for the same benchmark and protocol.
- Statistical reliability: mean ± SD or CIs over several seeds/runs; significance tests
  where differences are small; no best-run cherry-picking.
- Ablation of every claimed component; hyperparameter sensitivity.
- Generalisation: multiple datasets, out-of-distribution or noise analysis where
  relevant; test-set contamination and leakage (including pre-training data overlap
  for large models) checked and reported.
- Efficiency: parameters, FLOPs, training/inference time, memory, hardware.
- Reproducibility (NeurIPS-style): code, data, model weights, compute resources,
  seeds, versions and execution details, or the reason they cannot be shared.
- Responsible AI: fairness, bias, privacy, security, dual use and compute/energy
  cost discussed; dataset licences and consent respected.

## Front matter

Title 10–16 words. Structured abstract 200–250 words: Background 35–45, Objective
25–35, Methods 45–60, Results 50–70 (benchmark comparison with numbers), Conclusion
30–40. Keywords/Index Terms 3–6 (field, method, task, dataset/domain if central,
evaluation focus); ACM venues: CCS Concepts plus keywords; IEEE: Index Terms.

## Structure and word budget

Standard journal version (main text < 9,000 words):

| Section | Concise mode | Detailed mode (subsections) |
|---|---|---|
| 0 Title, Abstract, Keywords | 300 | |
| 1 Introduction | 900 | 1.1 Context 250 · 1.2 Technical problem and limits of existing methods 200 · 1.3 Gap and proposed solution 150 · 1.4 Contributions 200 · 1.5 Key results in brief 50 · 1.6 Organisation 50 |
| 2 Related Work and Research Gap | 1,300 | 2.1 Related work: classical → recent → closest approaches 800 · 2.2 Datasets and benchmarks 150 · 2.3 Research gap and positioning 350 |
| 3 Problem Formulation, Proposed Method and Experimental Setup | 2,600 | 3.1 Problem formulation 350 · 3.2 Method overview 150 · 3.3 Architecture and modules 500 · 3.4 Training, inference and complexity 450 · 3.5 Datasets and preprocessing 350 · 3.6 Baselines and metrics 400 · 3.7 Implementation and reproducibility 400 |
| 4 Results and Analysis | 2,700 | 4.1 Main results 500 · 4.2 Comparison with baselines and SOTA 450 · 4.3 Efficiency and computational cost 300 · 4.4 Ablation 450 · 4.5 Robustness, sensitivity and generalisation 400 · 4.6 Error analysis and qualitative examples 300 · 4.7 Discussion 300 |
| 5 Limitations, Ethics, Broader Impact and Practical Implications | 600 | technical and dataset limitations; fairness/privacy/security risks; compute cost; who can use the method for what |
| 6 Conclusion and Outlook | 400 | problem, method, main finding, contribution, specific future work |
| Total | ≈ 8,800 | |

Extended journal version (journal allows): main text 8,000–11,900 (Introduction
800–1,100; Related Work and Problem Formulation 1,300–2,000; Method and Setup
2,400–3,300; Results and Analysis 2,500–4,000; Discussion, Limitations, Ethics
700–1,000; Conclusion 300–500). Conference version: 5,500–7,500 words, page limit
wins. 5–7 tables and 3–5 figures recommended.

## Concise mode — key content per section

1. Technical problem and why it matters → what current methods cannot do → idea →
   contributions as a short list of specific, verifiable items ("We design …",
   "We evaluate … on …", each with its evidence) → one-sentence result summary.
2. Narrative from classical to recent to closest work, with the reason each
   stage fell short; explicit gap; positioning.
3. Formal problem, method, training/inference, data, baselines, metrics, settings.
4. Main results, fair comparison with uncertainty, efficiency, ablation, robustness,
   failures, interpretation.
5. Honest limitations and responsible-use statement (mandatory "Limitations" section
   for ACL venues).
6. Integrated conclusion and concrete next steps.

## Detailed mode — placement

- Figure 1 "Overall architecture" (3.2 or 3.3), draw.io XML when redrawn.
- Equations: problem objective in 3.1; module equations in 3.3; loss and optimisation in
  3.4; metric definitions in 3.6 (only non-standard ones need formulas).
- Algorithm 1 "Training / inference procedure" (3.4); complexity analysis in 3.4.
- Table "Dataset statistics" (3.5): sizes, classes, splits, licences.
- Table "Baseline methods" (3.6), optional when baselines are few.
- Table "Experimental settings and hyperparameters" (3.7): search range, selected
  value, selection method, seeds, runs; hardware and software versions in text or
  Appendix B.
- Table "Main results" (4.1) and table "Comparison with SOTA" (4.2) with mean ± SD and
  significance markers; figure "Performance comparison".
- Table "Efficiency" or columns for parameters, FLOPs, time, memory (4.3).
- Table "Ablation study" (4.4).
- Table/figure "Robustness and sensitivity" (4.5): hyperparameters, noise, OOD,
  cross-dataset.
- Figure "Qualitative examples / visualisation" and failure cases (4.6).

## Reporting standards

Venue checklists: NeurIPS/ICML/ICLR reproducibility and ethics checklists, ACL
Responsible NLP checklist (Limitations section required), ACM artifact badges where
offered. Model cards and data/datasheet cards in the supplement. Disclose generative-AI
writing/coding assistance where the venue requires it. Medical or human-subject data:
add the relevant guideline from medical-ai.md.

## Reference balance (targets from writing-rules.md)

Foundational 10–20%, recent SOTA 35–50%, datasets/benchmarks 10–20%,
methodological/theoretical 10–20%, ethics/fairness/reproducibility 5–10%. Preprints
only when no peer-reviewed version exists; cite the published version when it does.

## Field-specific Q1 checks (add to checklists.md B)

- Is each claimed component supported by an ablation?
- Are baselines strong, recent and run under the same protocol?
- Are results averaged over seeds with uncertainty and, where needed, significance?
- Are efficiency and compute cost reported?
- Is leakage/contamination excluded and generalisation tested beyond one dataset?
- Are code, data and settings sufficient for reproduction?
