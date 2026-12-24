"""Find text that is too dense to read. usage: check_voice.py [lectureNN ...]   (-v lists every hit)

A sentence is dense when it is long, lists many things, or explains more than one term in brackets.
A paragraph is dense when it is long. Code excerpts are left out. Latin words count as two characters.
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).parent.parent
args = [a for a in sys.argv[1:] if a != "-v"]
names = args or sorted(p.name for p in (ROOT / "lectures").iterdir() if (p / "content").exists())
size = lambda s: len(re.findall(r"[一-鿿]", s)) + 2 * len(re.findall(r"[A-Za-z0-9.%$_/-]+", s))
total = [0] * 6
for name in names:
    hits, paras, sents = {"long": [], "list": [], "brackets": [], "semicolon": [], "para": []}, 0, 0
    for f in sorted((ROOT / "lectures" / name / "content").glob("*.html")):
        t = re.sub(r"<pre.*?</pre>", "", f.read_text(), flags=re.S)
        t = re.sub(r'<section class="sec" id="sources">.*?</section>', "", t, flags=re.S)
        t = re.sub(r'<p class="muted small legend">.*?</p>', "", t, flags=re.S)
        for p in re.findall(r"<(?:p|li)[ >].*?</(?:p|li)>", t, re.S):
            text = re.sub(r"<[^>]+>", "", p).strip()
            paras += 1
            if size(text) > 120: hits["para"].append(text)
            for s in re.split(r"(?<=[。！？])", text):
                if not s.strip(): continue
                sents += 1
                if size(s) > 55: hits["long"].append(s)
                if s.count("、") >= 4: hits["list"].append(s)
                if s.count("（") >= 2: hits["brackets"].append(s)
                if "；" in s: hits["semicolon"].append(s)
    row = [sents] + [len(hits[k]) for k in ("long", "list", "brackets", "semicolon", "para")]
    total = [a + b for a, b in zip(total, row)]
    print(f"{name}: sentences {row[0]}, long {row[1]}, lists {row[2]}, brackets {row[3]}, semicolons {row[4]}, long paragraphs {row[5]} of {paras}")
    if "-v" in sys.argv:
        for k, v in hits.items():
            for s in v: print(f"  [{k}] {s.strip()[:160]}")
print("all: sentences {}, long {}, lists {}, brackets {}, semicolons {}, long paragraphs {}".format(*total))
