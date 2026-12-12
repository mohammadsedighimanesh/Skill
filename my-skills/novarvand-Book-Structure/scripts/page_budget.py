r"""Pages <-> words for a book. Estimate only; confirm with one laid-out chapter.

  python page_budget.py --pages 200 --trim vaziri --chapters 8 [--visual 0.12] [--front 10] [--back 12]
  python page_budget.py --words 55000 --trim vaziri
"""
import argparse
import math

WPP = {"roqei": 250, "vaziri": 300, "rahli": 475, "a4": 500, "6x9": 430, "7x10": 520}  # measured with book_docx.py defaults, full text page
a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
a.add_argument("--pages", type=int)
a.add_argument("--words", type=int)
a.add_argument("--trim", choices=WPP, default="vaziri")
a.add_argument("--chapters", type=int, default=0)
a.add_argument("--visual", type=float, default=0.12, help="share of body pages taken by figures, tables, formulas")
a.add_argument("--front", type=int, default=10, help="front matter pages")
a.add_argument("--back", type=int, default=12, help="references, glossary, index pages")
a.add_argument("--wpp", type=int, help="measured words per full page, replaces the default")
o = a.parse_args()
if bool(o.pages) == bool(o.words):
    a.error("give either --pages or --words")
if not 0 <= o.visual < 0.9:
    a.error("--visual must be between 0 and 0.9")
w = o.wpp or WPP[o.trim]
eff = w * (1 - o.visual)
if o.pages:
    body = o.pages - o.front - o.back
    if body <= 0:
        a.error("no page is left for the body")
    words = round(body * eff, -2)
else:
    words = o.words
    body = math.ceil(words / eff)
print(f"trim {o.trim}: {w} words on a full page, {eff:.0f} after {o.visual:.0%} visuals")
print(f"total pages {body + o.front + o.back} = front {o.front} + body {body} + back {o.back}")
print(f"body words {words:,.0f}")
if o.chapters:
    print(f"average chapter: {body / o.chapters:.1f} pages, {words / o.chapters:,.0f} words ({o.chapters} chapters)")
    if words / o.chapters < 3000:
        print("note: thin chapters, consider fewer")
    if words / o.chapters > 12000:
        print("note: heavy chapters, consider more")
