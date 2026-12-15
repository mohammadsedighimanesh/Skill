r"""Find repetition and worn-out wording in Persian or English manuscripts.

  python check_style.py --text paper/sections [--lang fa|en] [--keep terms.txt] [--report paper/style_check.md]

Reports: stock words and phrases, repeated phrases (4+ words) and near-identical sentences across files, repeated
sentence openings, overused words, flat sentence rhythm. --keep: technical terms (one per line) that must stay
identical and are never reported as overused. It gives hints for an editor, it is not an AI detector. Standard library only.
"""
import argparse, collections, difflib, glob, html, os, re, sys, zipfile

EN = r"""delv(?:e|es|ing)|tapestr\w+|testament to|pivotal|intricate|intricac\w+|underscor\w+|showcas\w+|foster(?:s|ing)?|seamless\w*|realm|multifaceted|nuanced|
groundbreaking|cutting-edge|game-chang\w+|ever-evolving|landscape of|plays? an? (?:crucial|vital|key|pivotal|significant) role|shed(?:s|ding)? light on|paves? the way|
in today's|in recent years|with the rapid (?:growth|development)|it is (?:important|worth|crucial) (?:to note|noting|to mention)|it should be noted|needless to say|in conclusion|
in the realm of|a wide range of|a plethora of|a myriad of|not only|leverag\w+|utiliz\w+|comprehensive(?:ly)?|robust(?:ly|ness)?|moreover|furthermore|additionally|notably|importantly|
bridg\w+ the gap|holistic\w*|transformative|unlock\w*|harness\w*|meticulous\w*|crucial(?:ly)?|paramount""".replace("\n", "")
FA = r"""می‌?\s?باشد|می‌?\s?باشند|می‌?\s?گردد|گردیده است|لازم به ذکر است|شایان ذکر است|قابل (?:ذکر|توجه) است|بدیهی است|در این راستا|در راستای|نقش (?:بسزایی|مهمی|کلیدی|حیاتی)|
از اهمیت (?:ویژه‌ای|بالایی|بسزایی)|در دنیای امروز|امروزه|در عصر (?:حاضر|دیجیتال)|با (?:رشد|گسترش|پیشرفت) (?:روزافزون|سریع)|نه تنها|در نهایت می‌توان گفت|به طور کلی|به‌طور کلی|
کارشناسان معتقدند|مطالعات نشان می‌دهد|تحقیقات نشان می‌دهد|نشان‌دهندهٔ|نشان‌دهنده‌ی|بیانگر|حاکی از|همچنین|علاوه بر این|افزون بر این|جامع|قدرتمند|بی‌نظیر|چشمگیر|شگرف|منحصربه‌فرد|
اولاً|ثانیاً|گاهاً|دوماً|چشم‌انداز|حول محور|گامی مهم""".replace("\n", "")
STOP = set("""the a an of to in and or is are was were be been for on with that this these those as by at from it its we our they their which not but can may also than then into between such
have has had will would if when while more most each other all some both there one two using used based study results data model method
و در به از که این آن را با برای است بود شد شده می ها های یک هر تا بر یا نیز اما هم باید نمی شود کند کرد دارد داشت اند خود ما آنها بین پژوهش نتایج داده روش مدل""".split())


def read(p):
    if p.lower().endswith(".docx"):
        x = zipfile.ZipFile(p).read("word/document.xml").decode("utf-8")
        return html.unescape(re.sub(r"<[^>]+>", "", x.replace("</w:p>", "\n\n")))
    return open(p, encoding="utf-8-sig", errors="replace").read()


def clean(t):
    t = re.sub(r"(?s)```.*?```|\$\$.*?\$\$|<!--.*?-->", " ", t)
    t = re.split(r"(?mi)^#+\s*(?:references|منابع|فهرست منابع)\s*$", t)[0]
    t = re.sub(r"(?m)^\s*(?:#|\||>|!\[).*$", "", t)
    return re.sub(r"[*_`]|\[(?:[\d,،\s–-]+)\]", "", t)


def sents(t):
    t = re.sub(r"\b(al|Fig|Eq|vs|e\.g|i\.e|Dr|No)\.", r"\1<dot>", t)
    return [s.replace("<dot>", ".").strip() for p in re.split(r"\n\s*\n", t) for s in re.split(r"(?<=[.!?؟])\s+", re.sub(r"\s+", " ", p)) if len(s.split()) > 2]


words = lambda s: re.findall(r"[^\W\d_]+(?:[‌'’-][^\W\d_]+)*", s.lower())

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--text", required=True); a.add_argument("--lang", choices=("fa", "en")); a.add_argument("--keep"); a.add_argument("--report")
    a = a.parse_args()
    fs = [a.text] if os.path.isfile(a.text) else sorted(f for e in ("md", "txt", "docx") for f in glob.glob(os.path.join(a.text, "*." + e)))
    if not fs:
        sys.exit("no text files in " + a.text)
    docs = {os.path.basename(f): clean(read(f)) for f in fs}
    alltext = "\n\n".join(docs.values())
    lang = a.lang or ("fa" if len(re.findall(r"[؀-ۿ]", alltext)) > len(re.findall(r"[a-zA-Z]", alltext)) else "en")
    keep = [k.strip().lower() for k in open(a.keep, encoding="utf-8-sig") if k.strip()] if a.keep else []
    S = [(d, s) for d, t in docs.items() for s in sents(t)]
    W = words(alltext)
    out = ["# Style check", "", "%d files, %d words, %d sentences, language %s" % (len(fs), len(W), len(S), lang)]

    pat = re.compile(r"(?<!\w)(?:%s)(?!\w)" % (FA if lang == "fa" else EN), re.I)
    hits = collections.defaultdict(list)
    for d, s in S:
        for m in pat.findall(s):
            if m.lower() not in keep:
                hits[m.lower()].append("%s: %s" % (d, s[:70]))
    out += ["", "## Stock wording (%d)" % sum(map(len, hits.values()))] + (["- **%s** ×%d, e.g. %s" % (k, len(v), v[0]) for k, v in sorted(hits.items(), key=lambda x: -len(x[1]))] or ["none"])

    grams = collections.defaultdict(set); G = collections.Counter()
    for i, (d, s) in enumerate(S):
        w = words(s)
        for n in (7, 6, 5, 4):
            for j in range(len(w) - n + 1):
                g = tuple(w[j:j + n])
                if sum(x not in STOP for x in g) >= 2:
                    G[g] += 1; grams[g].add(d)
    rep, seen = [], []
    for g, c in sorted(G.items(), key=lambda x: (-len(x[0]), -x[1])):
        t = " ".join(g)
        if c > (2 if len(g) == 4 else 1) and not any(t in k for k in keep) and not any(t in o or len(set(g) & set(o.split())) >= len(g) - 1 for o in seen):
            seen.append(t); rep.append("- “%s” ×%d (%s)" % (t, c, ", ".join(sorted(grams[g]))[:80]))
    out += ["", "## Repeated phrases"] + (rep[:30] or ["none"])

    near = []
    L = [(d, s, set(words(s))) for d, s in S if len(words(s)) >= 8]
    for i in range(len(L)):
        for j in range(i + 1, len(L)):
            x, y = L[i][2], L[j][2]
            if len(x & y) / len(x | y) > 0.6 and difflib.SequenceMatcher(None, L[i][1], L[j][1]).ratio() > 0.75:
                near.append("- %s: %s\n  - %s: %s" % (L[i][0], L[i][1][:110], L[j][0], L[j][1][:110]))
    out += ["", "## Nearly identical sentences"] + (near[:20] or ["none"])

    op = collections.Counter(" ".join(words(s)[:2]) for _, s in S)
    run = ["- %s: three sentences in a row start with “%s”" % (S[i][0], words(S[i][1])[0]) for i in range(len(S) - 2) if S[i][0] == S[i + 2][0] and words(S[i][1]) and all(words(S[i + k][1])[:1] == words(S[i][1])[:1] for k in (1, 2))]
    lim = max(3, round(len(S) * 0.03))
    out += ["", "## Sentence openings"] + (["- “%s” opens %d sentences" % x for x in op.most_common(12) if x[1] >= lim] + run[:10] or ["varied"])

    c = collections.Counter(w for w in W if w not in STOP and len(w) > 3 and not any(w in k.split() or w == k for k in keep))
    over = ["- %s ×%d (%.1f per 1000 words)" % (w, n, 1000 * n / len(W)) for w, n in c.most_common(15) if n >= 5 and 1000 * n / len(W) > 5]
    out += ["", "## Frequent words (technical terms stay; vary only ordinary words)"] + (over or ["none"])

    n = [len(s.split()) for _, s in S]
    if len(n) > 9:
        m = sum(n) / len(n); cv = (sum((x - m) ** 2 for x in n) / len(n)) ** 0.5 / m
        out += ["", "## Rhythm", "- mean %.1f words, shortest %d, longest %d, variation %.2f%s" % (m, min(n), max(n), cv, " (flat: below 0.40)" if cv < 0.4 else ""),
                "- sentences over 40 words: %d" % sum(x > 40 for x in n)]
    s = "\n".join(out) + "\n"
    if a.report:
        open(a.report, "w", encoding="utf-8").write(s)
    print(s)
