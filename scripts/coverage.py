"""Slide coverage and length of one lecture. usage: coverage.py lectureNN

Prints slides shown twice or out of order, slides with more than 320 characters under them, the number of
supplement boxes, and Chinese characters against the target (about 170 per slide shown + 1500).
"""
import json, re, sys
from pathlib import Path

lec = Path(__file__).parent.parent / "lectures" / sys.argv[1]
meta = json.loads((lec / "lecture.json").read_text())
FIG = re.compile(r"\{\{figs? ([\d ]+)\|[^}]*\}\}")
cjk = lambda s: len(re.findall(r"[一-鿿]", re.sub(r"<[^>]+>", "", s)))
seen, bad, chars, supp, long_ = [], 0, 0, 0, []
for slug, _ in meta["nav"]:
    t = (lec / "content" / f"{slug}.html").read_text()
    chars += cjk(t) + cjk(meta["pages"][slug]["title"] + meta["pages"][slug]["lede"])
    supp += t.count('<aside class="supp">')
    parts = FIG.split(re.sub(r'<aside class="supp">.*?</aside>', "", t, flags=re.S))
    for nums, after in zip(parts[1::2], parts[2::2]):
        seen += [int(x) for x in nums.split()]
        n = cjk(after.split("</section>")[0])
        if n > 320: long_.append(f"{nums.strip()}({n})")
        if n == 0: bad += 1; print(slug, "no text under slide", nums)
dup = sorted({n for n in seen if seen.count(n) > 1})
order = [b for a, b in zip(seen, seen[1:]) if b < a]
print(f"slides shown {len(seen)}, shown twice: {dup}, out of order: {order}, more than 320 characters: {' '.join(long_) or 'none'}")
print(f"supplement boxes {supp}, characters {chars}, target about {170 * len(seen) + 1500}")
sys.exit(1 if bad or dup else 0)
