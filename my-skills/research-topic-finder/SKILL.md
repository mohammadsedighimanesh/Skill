---
name: research-topic-finder
description: Suggests research topics for a journal paper or a thesis/dissertation, each tied to a real research gap and real, traceable base papers, with honest scoring, a comparison table and a final recommendation. Three routes - direct (model knowledge), search-assisted (searches the literature itself), or the 3-stage Scopus AI method (search prompts, analysis of pasted results, proposals). Use when the user asks for a paper topic, thesis topic, research idea or Scopus search prompts. Triggers: موضوع مقاله، موضوع پایان‌نامه، پیشنهاد موضوع، ایدهٔ پژوهش، جستجوی اسکوپوس، پرامپت اسکوپوس؛ research topic, thesis topic, paper topic, dissertation topic, research gap, Scopus search, Scopus AI.
---

# Research Topic Finder

Finds and proposes publishable paper topics or feasible thesis topics, grounded in real literature.

## Language
- Talk to the user in Persian.
- Write output files in the language the user chooses (ask once; default Persian). Titles are always given in both Persian and English.
- Scopus AI prompts and Boolean strings are always in English (Scopus works best in English).

## Non-negotiable rules
1. **Real sources only.** Every base paper and extra reference must exist and be traceable (title, authors, journal, year, DOI, link). Never invent a title, author, journal, year or DOI. This rule overrides every other request.
2. **Unverified = labelled.** If a source cannot be checked with a tool in this session, tag it `[needs-verification]` and offer to search; never fill gaps with guesses. Every proposal file ends with a list of the remaining `[needs-verification]` items.
3. **Honest assessment.** Scores are realistic; weak publishability, feasibility or data access is stated plainly. The total must equal the sum of the sub-scores. Give an honest acceptance-chance (paper) or completion-risk (thesis) note; no promises.
4. **Fit to target.** Each topic must fit the declared article type (paper) or degree level (thesis). If a topic fits a different type better, say so explicitly instead of forcing it.
5. **Diversity.** Proposals are clearly different from each other (not variants of one idea) and each answers one specific, defensible gap.
6. **Style.** Advisory, precise, compact. Avoid filler: "It is important to note that", "Furthermore", "Moreover", "In addition", and decorative "robust / comprehensive / leverage".

## Step 0 - Set up
1. Determine `target`: `paper` or `thesis`. If unclear, ask.
2. Collect inputs from [references/inputs.md](references/inputs.md). Ask only for the required fields that are missing, in one short Persian message; use the defaults for the rest and state them.
3. Choose the route (below). Tell the user which route you are taking and why, in one line.
4. Work in the user's project folder; create `topics/` if missing.

## Route selection
| Route | When | Sources come from |
|---|---|---|
| **B. Search-assisted** (default) | Any search tool/skill is available | Live search results, verified |
| **C. Scopus AI** | User asks for Scopus / Scopus AI, has Scopus access, or wants their own database search | Results the user pastes or saves |
| **A. Direct** | No search tools, or user wants a quick brainstorm | Model knowledge; every source `[needs-verification]` unless checked |

The user can switch routes at any point; keep the files already produced.

## Route A - Direct
1. Briefly analyse the field: recent trends, saturated topics, under-studied problems, practical challenges, and (paper) hot topics in target journals.
2. Identify opportunities that fit the article type (paper) or degree level and timeframe (thesis).
3. Write the proposals with [references/proposal-template.md](references/proposal-template.md), then the comparison table and final recommendation.
4. Mark every source you have not verified `[needs-verification]` and offer to switch to Route B to verify them.
5. Save to `topics/03_proposals.md`.

## Route B - Search-assisted (default)
Use whatever is available, in this order of preference:
- `paper-search:paper-search` - keyword search and DOI lookup (OpenAlex).
- `citation-management` - verify DOIs and metadata, format references.
- `literature-review` - structured mapping of a field when depth is needed.
- Web search / fetch - publisher pages, Google Scholar, journal aims & scope, recent special issues.

Steps:
1. **Search plan.** Build 5-7 queries covering the five angles in [references/scopus-route.md](references/scopus-route.md) (state of the art and trends; gaps and open problems; emerging methods; applications and interdisciplinary links; highly cited recent work), within the year range. Save the queries to `topics/01_search_prompts.md`.
2. **Search.** Run the queries; keep title, authors, venue, year, DOI, citation count and a one-line note per relevant hit. Prefer indexed journals (Scopus/WoS, ideally Q1-Q2).
3. **Analyse.** Produce the four-part analysis of Stage 2 in [references/scopus-route.md](references/scopus-route.md) (clusters, trends and saturation, candidate gaps, potential base papers). Every claim points to a found source. Save to `topics/02_analysis.md`.
4. **Propose.** Each proposal links to one gap from step 3 and uses found and verified sources. Save to `topics/03_proposals.md`.
5. **Verify.** Check every DOI in the proposals (DOI lookup or `citation-management`). Anything that fails is corrected from the real record or tagged `[needs-verification]`.
6. (Paper) If a target journal is named, check its aims & scope and say whether each topic fits.

## Route C - Scopus AI (user's 3-stage method)
Follow [references/scopus-route.md](references/scopus-route.md) exactly:
1. **Stage 1** - generate numbered Scopus AI prompts with angle and Boolean equivalent. Save to `topics/01_search_prompts.md`. Ask the user to run them and return the results under each prompt number, either pasted in chat or saved to a file (suggest `topics/scopus_results.md`). Stop and wait.
2. **Stage 2** - analyse only the returned results. Save to `topics/02_analysis.md`. Show a short Persian summary and ask the user to confirm or adjust the gaps before proposing.
3. **Stage 3** - propose topics tied to Stage 2 gaps. Save to `topics/03_proposals.md`.

If search tools are available, you may verify DOIs from the pasted results, but do not add outside sources to the Stage 2 analysis; extra sources in Stage 3 must be verified or tagged.

## Output files
```
topics/
  01_search_prompts.md   routes B and C
  scopus_results.md      route C, written by the user (optional; chat paste also accepted)
  02_analysis.md         routes B and C
  03_proposals.md        all routes: inputs used, proposals, comparison table, recommendation, needs-verification list
```
Start each file with a short header: target, field, route, date, inputs used. If a file exists, ask before overwriting; otherwise add a numbered suffix (e.g. `03_proposals_v2.md`).

## Hand-off
After the user picks a topic:
- Confirm the chosen title and record it at the top of `topics/03_proposals.md` as `Selected topic:`.
- Suggest the next skill: `paper-writer` for papers, `thesis-writer` for theses. Pass on the chosen proposal, its base paper and references, and `topics/02_analysis.md`.
- If the user wants a deeper literature review first, suggest `literature-review`.

## Quality checklist (before delivering)
- [ ] Number of proposals matches the request (default at least 3) and they are clearly different.
- [ ] Every proposal fits the article type / degree level and the stated constraints and data.
- [ ] Every source is verified or tagged `[needs-verification]`; nothing invented.
- [ ] Sub-scores sum to the total; weaknesses are visible.
- [ ] Comparison table and final recommendation present; recommendation cites the user's inputs.
- [ ] Files saved; remaining `[needs-verification]` list at the end of `03_proposals.md`.
