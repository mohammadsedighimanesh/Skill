# Profile — Engineering (optimisation / systems / data-driven engineering)

Use for engineering, operations research, energy, logistics, supply-chain and system
design papers built on a mathematical model and/or a data-driven engineering method.
Clinical or athlete data → medical-ai or sports-science-ai. Pure ML method papers →
computer-science-ai. Shared rules: writing-rules.md; checklists: checklists.md.

Items marked **[ML]** apply only when a learning/data-driven model is part of the
method; items marked **[OPT]** only when an optimisation model is formulated.

## Field-specific scientific requirements

- Construct validity: the mapping from inputs to the target/objective is physically and
  logically valid; no reverse formulation (target used to build its own predictor).
- Signal/data pipeline transparency (when signals or sensors are used): sampling rate,
  filter type/order/cut-off for every channel, phase alignment across channels.
- Simplifications validated: each simplifying assumption justified and its effect
  shown by sensitivity analysis.
- Frameworks and standards: coordinate systems, units and conventions defined;
  compliance with domain standards stated (e.g. ISB for biomechanics, IEC/ISO where
  relevant).
- Reference-label quality [ML]: noisy or subjective references have quantified
  reliability and managed label noise.
- Value for cost: advantage over a simpler/cheaper existing solution in cost, time and
  accuracy is demonstrated, not asserted.
- Verification (implementation correct: unit and boundary tests, control instance,
  analytical/reference solution) and validation (right problem solved: independent
  data, agreement with real observations, in-sample vs out-of-sample) both reported.

## Front matter

Defaults of writing-rules.md §6 (title ≤ 15 words naming method and application).

## Structure and word budget (main text < 9,000 words)

| Section | Concise mode | Detailed mode (subsections) |
|---|---|---|
| 0 Title, Abstract, Keywords | 300 | title; abstract ~250; 5–7 keywords |
| 1 Introduction | 950 | 1.1 Context and motivation 350 · 1.2 Problem and gap 250 · 1.3 Objective and contributions 250 · 1.4 Paper organisation 100 |
| 2 Literature Review | 1,450 | 2.1 Analytical review 900 · 2.2 Research gap 300 · 2.3 Positioning and review table 250 |
| 3 Problem Statement and Methodology | 2,400 | 3.1 Problem statement 450 · 3.2 Assumptions 200 · 3.3 Notation 250 · 3.4 Mathematical formulation 800 · 3.5 Solution approach 400 · 3.6 Experimental setup and data 300 |
| 4 Results and Discussion | 2,400 | 4.1 Case study and main results 600 · 4.2 Comparison with baselines/SOTA 250 · 4.3 Ablation, qualitative and error analysis 250 · 4.4 Sensitivity analysis 700 · 4.5 Scalability, verification and validation 150 · 4.6 Discussion and limitations 450 |
| 5 Managerial Insights and Practical Implications | 700 | decision lessons; stakeholder implications; link to sector goals |
| 6 Conclusions and Outlook | 700 | integrated conclusion; main limitation; specific outlook |
| Total | ≈ 8,900 | |

If a subsection does not apply (e.g. no ML → 4.3 shrinks), move its words to 4.1/4.4.

## Concise mode — key content per section

1. Problem-driven introduction; contributions measurable.
2. Evolution-of-solutions narrative of the core studies; explicit gap; survey table.
3. Precise problem, justified assumptions, complete notation, numbered objective and
   constraints, solution approach, experimental setup.
4. Real case-study results, fair baselines, relevance-chosen sensitivity analyses,
   scalability, discussion with honest limitations.
5. Decisions for managers, operators, policymakers, with conditions and effects.
6. Integrated conclusion and technical outlook.

## Detailed mode — placement of figures, tables, equations, algorithms

**Section 1** — Figure "Motivation/context": the system, process or application in its
real environment. Placed in 1.1.

**Section 2** — Survey table after 2.1, introduced in text; columns: Reference | Kind
(economic / environmental / energy / social / other) | Objective(s) | Decisions |
Methodology | Uncertainty treatment | Case study / data | Main limitation or
difference from this study. Last row "This study". Analytical synthesis after it.

**3.1 Problem statement** — components, scope, boundaries; inputs, outputs, objective
and constraints in words. Figure "Problem schematic": system/network structure (nodes,
flows, interfaces), drawn as draw.io XML, linked in text to the formulation.

**3.2 Assumptions** — listed, each with rationale and the concept it simplifies.

**3.3 Notation** — indices, parameters, decision variables with definitions and units;
nomenclature table recommended when symbols are many.

**3.4 Mathematical formulation [OPT]** — objective function as Eq. (1); flow/balance,
capacity and domain constraints from Eq. (2); physical/engineering performance
constraints (capacity, energy, stability) numbered; one explanatory sentence after
each constraint group. 3.4.1 Linearisation/reformulation if nonlinear (max, sign,
CVaR, risk terms) with new numbered equations. For a data-driven method: model
equations, loss function and metric formulas instead.

**3.5 Solution approach** — exact solver (e.g. CPLEX/Gurobi/GAMS), linearisation,
decomposition, or (meta)heuristic for large instances. Algorithm 1 pseudocode when a
heuristic/metaheuristic or custom procedure is used. Model-size table [OPT]: numbers of
binary, continuous and free variables and constraints as functions of problem size,
with counting formulas where possible. Verification steps stated here.

**3.6 Experimental setup and data** — figure "Data pipeline" from raw data to final
features with stages and dimensions (when data are processed); 3.6.1 data source,
size, domain, preprocessing, train/validation/test split [ML]; 3.6.2 baselines
(classical, recent, SOTA) and selection criteria; 3.6.3 metrics with formulas
(e.g. RMSE, precision, recall, F1, AUC for ML; gap %, CPU time for optimisation);
3.6.4 hyperparameters and protocol [ML]: cross-validation, search, seeds, runs,
hyperparameter table (value, search range, selection method); 3.6.5 implementation:
language, framework, solver, hardware (full detail → Appendix B).

**4.1 Case study and main results** — case description, parameter sources and
estimation; table "Case-study parameters" (value, unit, distribution if stochastic);
table "Main solution" (key decisions/assignments, objective value, solution time, key
metrics); figure "Solution visualisation" (optimised configuration on a map or system
diagram).

**4.2 Comparison with baselines/SOTA** — table "Comparison with baselines" with
absolute values, gap % and, for stochastic methods, mean ± SD over runs and a suitable
test. Cross-paper SOTA comparison only on the same benchmark and protocol.

**4.3 Ablation, qualitative and error analysis** — ablation table (component removed →
effect); qualitative examples (embeddings, maps, attention/activation maps); failure
cases with reasons.

**4.4 Sensitivity analysis** — one subsection per key parameter chosen for relevance
(typically 3–4: e.g. conservatism/objective weight, risk confidence level, a
domain coefficient such as efficiency or recovery rate, demand/load scale). Each: range
varied, effect on objective, risk/secondary metric and solution time, one table plus
one or two figures, analytical interpretation.

**4.5 Scalability, verification and validation** — table + figure over several large
instances (solution time, objective, gap); show exponential growth when present;
validation against independent data or real observations; uncertainty (CI/SD over runs).

**4.6 Discussion and limitations** — why the results occur, patterns across the
sensitivity analyses, link to gap and contributions, limitations of method, data and
generalisability.

**Section 5** — no new numbers; decisions, conditions, expected effects; connection to
sustainability, circular economy, resilience or other sector goals where relevant.

**Section 6** — integrated prose; outlook such as exact/decomposition algorithms, new
risk measures, other uncertainty models (robust, distributionally robust, stochastic),
emerging technologies — only those that follow from the limitations.

## Reporting and reproducibility

No single mandatory guideline. Report exact tool and library versions, solver
settings and tolerances, hardware, seeds, number of runs, configuration files; provide
code, data and instances or explain restrictions (Appendix H).

## Field-specific Q1 checks (add to checklists.md B)

- Is the formulation correct, complete and consistent with the notation?
- Are assumptions justified and their effect tested?
- Is the solution approach verified against exact solutions on small instances?
- Is scalability demonstrated on realistic instance sizes?
- Is value over a simpler/cheaper alternative shown?
