# Inputs

Ask only for missing **required** fields, in one Persian message. For optional fields, use the default and state it.
Columns: P = used for papers, T = used for theses.

| Field | P | T | Required | Options / default |
|---|---|---|---|---|
| Target | x | x | yes | `paper` or `thesis` |
| Field of study / specialty | x | x | yes | free text |
| Interest area / sub-area | x | x | no | e.g. AI, behavioural finance, renewable energy, knowledge management |
| Article type | x |  | yes (paper) | empirical research, narrative review, systematic review / meta-analysis, case study, conceptual / theoretical, short communication / letter, methods paper. If unknown: "no preference" and suggest a type per topic |
| Target journal or level | x |  | no | journal name, or Q1 / Q2 |
| Degree level |  | x | yes (thesis) | bachelor's, master's, PhD |
| Preferred research method | x | x | no | quantitative, qualitative, mixed, no preference (default) |
| Available data / resources | x | x | no | dataset, industry access, lab, none (default: unknown, flag data risk) |
| Practical constraints | x | x | no | time, budget, equipment, industry access |
| Number of proposals | x | x | no | default at least 3 |
| Year range for base papers | x | x | no | default 2020 onward |
| Number of search prompts (routes B, C) | x | x | no | default 5-7 |
| Output language | x | x | no | default Persian; titles always Persian + English |
| Route | x | x | no | B if tools exist, else A; C on request |

## Fit rules by article type (paper)
- **Empirical**: testable question, obtainable data, clear analysis method.
- **Systematic review / meta-analysis**: enough primary studies and a clear, reproducible search strategy; for meta-analysis, comparable effect sizes.
- **Narrative review**: a field large enough to synthesise and a fresh organising angle.
- **Conceptual / theoretical**: a genuinely new, arguable theoretical problem.
- **Case study**: a rich, accessible case.
- **Short communication / letter**: one sharp, timely finding or argument.
- **Methods paper**: a new or improved method with a way to validate it.

## Fit rules by degree level (thesis)
- **Bachelor's**: narrow, well-bounded, mostly replication or application; a few months.
- **Master's**: bounded and feasible within about a year; one clear contribution.
- **PhD**: broad and deep enough for several chapters and multiple papers; multi-year; original contribution.
- A thesis topic must have enough scope for a multi-chapter, multi-month study, not just a narrow publishing angle.
