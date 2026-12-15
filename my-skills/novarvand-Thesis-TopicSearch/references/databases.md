# Databases and access

Checked December 2026. Products and prices change: confirm on the product page before telling the owner something is free or included.

## Database AIs (method 2: the owner runs the prompt)

| Service | Good for | Access | Note |
|---|---|---|---|
| Scopus AI (Elsevier) | Topic overview, concept map, emerging themes, foundational papers, Deep Research report | Institution subscription | Plain-language questions. "Show Copilot steps" reveals the keyword string it used; ask the owner to copy it too |
| LeapSpace (Elsevier) | Deep Research over full text plus Scopus records, compare tables, funding | Institution plan, individual plan, limited free tier | Launched January 2026. Took the place of ScienceDirect AI, whose own "Ask" page ended on 31 March 2026 |
| ScienceDirect (Elsevier) | Full text of Elsevier journals and books | Search is free, full text by subscription | For AI answers on this content use LeapSpace |
| Web of Science Research Assistant (Clarivate) | Understand a topic, guided literature review, find a journal | Institution subscription | Conversational; confirms the research question, then the search |
| Consensus, Elicit, SciSpace, Scite | Quick evidence answers, comparison tables, citation context | Free tier + paid | Coverage differs from Scopus / WoS; verify every reference |
| Perplexity, ChatGPT, Gemini research modes | Wide scan, grey literature | Free tier + paid | Highest risk of wrong references: verify each DOI |

## Classic databases by field

| Field | Databases |
|---|---|
| All | Scopus, Web of Science, Dimensions, Lens, Google Scholar, OpenAlex, Semantic Scholar |
| Engineering, computer science | IEEE Xplore, ACM Digital Library, Engineering Village (Compendex), arXiv, DBLP |
| Medicine, health, sport | PubMed, Embase, Cochrane Library, CINAHL, SPORTDiscus, ClinicalTrials.gov |
| Psychology, education | PsycINFO, ERIC |
| Management, economics, finance | ABI/INFORM, Business Source, EconLit, SSRN, Emerald Insight |
| Humanities, law | JSTOR, Project MUSE, MLA, HeinOnline, Philosopher's Index |
| Chemistry, materials | SciFinder, Reaxys, ACS, RSC |
| Publishers | SpringerLink, Wiley, Taylor & Francis, Sage, Nature, MDPI |
| Iranian | SID, Magiran, CIVILICA, Noormags (نورمگز), IranDoc / Ganj (ایرانداک، گنج), Ensani.ir (پرتال جامع علوم انسانی) |

For an Iranian topic always check IranDoc and SID for the same title in Persian.

## Open sources Claude can search itself (method 1)
OpenAlex (free key raises the daily budget: `OPENALEX_API_KEY`), Crossref, PubMed, Semantic Scholar, arXiv, web search. They do not contain Scopus AI or Web of Science analysis; say this instead of writing "searched in Scopus".

## Official keys (method 3)
Elsevier Developer Portal (Scopus and ScienceDirect APIs: a new key returns no data until Elsevier verifies the institution's entitlement; weekly quotas), IEEE Xplore API, Springer Nature API, Clarivate API (institution agreement). The owner registers, accepts the terms and sets the key as an environment variable.

## Access rules (tell the owner before method 2 or 3)
- **Elsevier sites.** The website, Scopus and LeapSpace terms forbid robots and automated tools that search or scrape, and a login is personal. So Claude does not drive these sites with the owner's account. Routes: the owner runs the prompt, or the official API. An institution licence or written permission that says otherwise decides.
- **Bringing results back.** The Scopus and LeapSpace terms allow use with an AI tool only in a closed, enterprise-type setting that does not train on the content or share it, and only a reasonable portion. Suggest returning **bibliographic data (title, authors, year, DOI) and the owner's own notes or summary** rather than bulk abstracts, and tell the owner their library can confirm what the licence allows.
- **Clarivate / Web of Science.** Terms were not readable when this file was written. Treat like Elsevier until the owner's library confirms.
- **Google Scholar** blocks automation: use it by hand.
- Do not download full texts in bulk and do not use pirate sites.
- Once DOIs are known, Claude can read title, abstract and open full text from open sources.
