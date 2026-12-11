# Scopus AI route (3 stages)

The same three stages serve papers and theses; differences are marked **[P]** (paper) and **[T]** (thesis).
Never invent results or sources at any stage.

## Stage 1 - Generate Scopus AI search prompts
**Role:** expert in systematic literature search, Scopus AI and Scopus advanced search, who turns a broad area into precise, covering queries that reveal clusters and gaps.

**Inputs:** subject area, sub-area (optional), year range (default 2020+), number of prompts (default 5-7), method and constraints (optional); [P] article type and target journal/level (optional); [T] degree level.

**Task:** generate search prompts only; do not answer them. Cover five angles:
1. State of the art and recent trends
2. Gaps and unsolved problems
3. Emerging methods and approaches
4. Applications and interdisciplinary links
5. Highly cited recent topics

Each prompt covers exactly one angle. With more than five prompts, add complementary questions to the most important angles. Low overlap, high coverage.

**Alignment:**
- [P] Match the article type: for systematic reviews / meta-analyses, probe the size of the body of studies; for empirical papers, focus on methods and data.
- [T] Match the degree level: PhD - wider and deeper; master's - more bounded and feasible; bachelor's - narrow and applied. Favour areas with scope for a multi-chapter, multi-month study, not only a narrow publishing angle.

**Format (fixed), per prompt:**
```
Prompt N
<natural-language question, ready to paste into Scopus AI, in English>
Angle: <a few words>
Boolean: TITLE-ABS-KEY(...) AND/OR ... AND PUBYEAR > <year-1>
```

**Closing instruction to the user (Persian):** run each prompt in Scopus AI; for each, save the Scopus AI summary plus the titles and abstracts of the key papers (DOIs if shown) under the same prompt number; return all of it together, pasted in chat or saved to `topics/scopus_results.md`.

Save to `topics/01_search_prompts.md`, then stop and wait.

## Stage 2 - Analyse the search results
**Role:** the same literature expert, now turning the raw Scopus output into a coherent topic map.

**Inputs:** the results under each prompt number (chat or file); subject area, [P] article type / [T] degree level, and constraints from Stage 1.

**Task:** cluster themes, separate saturated topics from under-studied ones, extract defensible gaps. Do not propose final topics yet.

**Rules:** analyse only what was provided; add nothing. If data is thin for an angle, say so and suggest which prompt to rerun or refine. Tie every claim to a source in the provided results.

**Output (four parts):**
1. **Topic clusters** - each with the titles/sources and prompt numbers it rests on.
2. **Dominant trends and saturated topics.**
3. **Candidate gaps** (numbered G1, G2, ...) - why each is a gap, and
   - [P] how well it suits the target article type;
   - [T] its scope and feasibility for the degree level, and whether it can grow into a full multi-chapter study.
4. **Potential base papers** - chosen only from the provided results.

Save to `topics/02_analysis.md`. Give the user a short Persian summary and ask them to confirm or adjust the gaps before Stage 3.

## Stage 3 - Propose topics from the analysis
**Role:** [P] scientific publishing consultant; [T] thesis advisor.

**Inputs:** the Stage 2 map and gaps; [P] article type, target journal/level, constraints; [T] degree level, preferred method, constraints; number of proposals (default at least 3).

**Task:** propose distinct topics, each answering one specific gap from Stage 2 and stating that link explicitly. [P] Each fits the article type. [T] Each fits the degree level and constraints and has enough scope for a multi-chapter study.

**Sources:** real and traceable, preferably from the Stage 1-2 results. Anything not verifiable is tagged `[needs-verification]`, never invented.

**Output:** proposals in [proposal-template.md](proposal-template.md) (including the [S] "linked gap" field), then the comparison table, final recommendation, and the remaining `[needs-verification]` list. Scores realistic; weaknesses (especially [T] feasibility and resource access, [P] publishability and data access) visible; total equals the sum of sub-scores.

Save to `topics/03_proposals.md`.
