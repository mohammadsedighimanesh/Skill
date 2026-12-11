---
name: ganjoor
description: Use when a Persian poem, verse, poet, metre or literary reference is needed or must be verified - Ferdowsi's Shahnameh, Hafez, Saadi, Rumi and others, from a local offline copy of the Ganjoor data.
---

# Ganjoor offline data

Location: `G:\AI_Tools\ganjoor-data` (read-only). See `README.md` and `API.md` for the layout.

- Poet: `poets/{poet}/poet.json`; collection: `poets/{poet}/{path}/_cat.json`; poem: `poets/{poet}/{path}/{poem}.json`. Shahnameh is under `poets/ferdousi/`.
- Search with Grep inside one poet's folder, not the whole tree. Persian ی/ک may appear in Arabic forms.
- Quote verses exactly as stored and give the ganjoor.net path. If a verse is not found, say so; never complete it from memory.
- The data is one digital edition; for scholarly claims name it and check a critical edition.
