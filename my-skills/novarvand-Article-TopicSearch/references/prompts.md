# Search prompts, analysis and hand-back

Method of the owner (three stages): prompts, analysis of returned results, topics.

## Five angles
1. State of the art and recent trends
2. Gaps and unsolved problems
3. Emerging methods
4. Applications and interdisciplinary links
5. Highly cited recent work

Default 5-7 prompts, one angle each; extra prompts deepen the most promising angle. Low overlap, high coverage. Fit the article type: for a systematic review probe how many primary studies exist; for an empirical paper ask about methods and data.

## Fixed form of each prompt
````
پرامپت شمارهٔ N
Where to run: <Scopus AI | LeapSpace | Web of Science Research Assistant | ...>
```
<English prompt, ready to paste>
```
زاویه: <few words>
Boolean: TITLE-ABS-KEY(("..." OR "...") AND ("...")) AND PUBYEAR > 2019 AND (DOCTYPE(ar) OR DOCTYPE(re))
````
`PUBYEAR > 2019` means 2020 onward: use the first wanted year minus one. Web of Science form: `TS=(("..." OR "...") AND ("...")) AND PY=(2020-2026)`.

## Shape by tool
**Scopus AI.** One clear question of one or two sentences in everyday English. No Boolean in the box; that is for classic Advanced Search. Then use Emerging themes and Concept map.
> What are the main unresolved problems in [topic] for [context] since [year], and which methods have been tried?

**Deep Research (LeapSpace or Scopus AI).** A fuller brief:
> Map research on [topic] in [context] from [year] to [year]. Report: (1) main themes and how crowded each is; (2) methods and datasets used; (3) limitations and future-work statements made by the authors themselves; (4) contradictions between studies; (5) problems that few studies address. For each point cite the papers with title, first author, journal, year and DOI. Separate what papers state from your own inference, and say where evidence is thin.

**Web of Science Research Assistant.** Choose the guided task (understand a topic / literature review / find a journal), give the question, confirm the search it proposes:
> Research question: [...]. Scope: [years, document types, field]. Focus on gaps and future directions reported in recent reviews and highly cited papers.

**Consensus / Elicit.** A narrow, answerable question:
> Does [X] improve [Y] in [population/context]?

**General AI research modes.**
> Find peer-reviewed papers on [topic] from [year] onward. Give only papers you can link to. For each: title, authors, journal, year, DOI, method, data, stated limitation. If you cannot confirm a DOI, write "not confirmed".

## What the owner brings back
Under each prompt number, for 8-15 papers: title, authors, journal, year, DOI, one-line key finding; plus the tool's themes or gaps in short. Paste in chat or save as `topics/search_results.md`. Remind the owner of the sharing limits in `databases.md`.

## Analysis (`02_analysis.md`)
Four parts, from the returned or found material only:
1. **Clusters**: each with its sources and prompt numbers
2. **Dominant and saturated topics**
3. **Gaps** G1, G2...: why it is a gap, gap type (evidence, method, population / context, theory, contradiction, practice), the sources that show it, how well it suits the article type
4. **Candidate base papers**

A gap stated by authors is stronger than one we infer: label `stated` or `inferred`. If data for an angle is thin, say so.
