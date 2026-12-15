# Sources: real, valid, and saying what we say

Used by `novarvand-Article-Writing`, `novarvand-Book-Writing` and `novarvand-Thesis-Writing`. `<work>` is `paper`, `book` or `thesis`.

## Three separate questions
1. **Does the work exist** and are author, title, year and DOI right? → `check_refs.py`
2. **Is the passage in it?** → `check_evidence.py`
3. **Does the passage support our sentence?** → reading. Nobody and nothing replaces this.

A correct DOI answers only the first one.

## Finding
- The owner's files come first. Search only with permission: `paper-search:paper-search`, `literature-review`, `citation-management`; or prompts for Scopus AI and others from `novarvand-Article-TopicSearch`.
- A title that an AI tool gives is a lead, not a source. Find its record first.
- Prefer the original study over a review that reports it; peer-reviewed over preprint (label preprints); the latest version of a guideline or standard.
- Persian: SID, Magiran, Noormags, Civilica, IranDoc. Many have no DOI: keep the page link and, for books, ISBN and page.
- Full text legally: open access, the author's version, the library, or the owner's copy. If only the abstract is available write `abstract only` in the evidence row and claim no more than it says.
- Reject predatory or hijacked journals; if unsure, say so.

## The evidence table (`<work>/evidence.csv`, UTF-8)
`id, section, sentence, ref, source_file, page, passage, support`

- `passage`: exact words in the source's language, enough to carry the claim (one to three sentences). It stays in this working file; it does not go into the text.
- `support`: `full` or `partial`. Partial means the sentence must be narrowed.
- One row per claim and source. If one sentence cites two sources for two facts, write two rows.
- Common knowledge of the field, the author's own results and own reasoning need no row. Own reasoning must be readable as such.

## From passage to sentence
- Keep numbers, units, population, period and every limiter (about, up to, at least, in this sample, may).
- Do not round, harden ("suggests" → "proves"), soften, generalise, or turn association into cause.
- "No significant difference" is not "the same".
- Paraphrase in new structure, not by replacing words. Word-for-word text goes in quotation marks with the page. Keep quotes short and rare.
- Cite the work you read. If you know a study only through another: "X, cited in Y", or get X.
- Conflicting sources: show both.

## Citation styles
| Style | In text | List |
|---|---|---|
| APA 7 | (Smith & Lee, 2023, p. 14); three or more authors: (Smith et al., 2023) | alphabetical, DOI as https://doi.org/... |
| Harvard | (Smith and Lee, 2023) | alphabetical; details differ by university: ask for its guide |
| Chicago author-date | (Smith and Lee 2023, 14) | alphabetical |
| MLA 9 | (Smith and Lee 14) | alphabetical |
| IEEE | [1], [2], [5]-[7] | in order of first citation |
| Vancouver | [1] or (1) or superscript | in order of first citation |

Persian APA: (رضایی و احمدی، ۱۴۰۰، ص. ۱۲)؛ سه نویسنده یا بیشتر: (رضایی و همکاران، ۱۴۰۰). Persian and Latin lists are usually separate, Persian first; the journal decides. For any journal, read its own guide: it wins over this table. `citation-management` formats BibTeX.

## Reference list rules
- Take each entry from the record (publisher, Crossref), not from memory. Never construct a DOI.
- Every cited work is in the list and every listed work is cited.
- Retracted papers: remove, or name the retraction if the paper is about it. A preprint that is now published: cite the published version.
