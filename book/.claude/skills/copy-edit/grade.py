"""Reading grade (Flesch-Kincaid) of a draft's own prose, and its hardest paragraphs.

Usage: python3 -I .claude/skills/copy-edit/grade.py [--list N] [--max G] "Drafts/file.md" ... | --selftest
--list N prints the N hardest paragraphs; --max G is the target grade (default 6).
Left out: front matter, blockquotes (change notes, prompts), headings, tables, markers, quotations
longer than a few words, and everything from "Source notes" or "Endnotes" on.
"""
# ponytail: syllables are counted by rule, so one paragraph can be off by a grade; use a dictionary if that ever decides something.
import re
import sys
from pathlib import Path

FIX = dict(engagement=3, people=2, business=2, businesses=3, idea=3, ideas=3, client=2, clients=2, quiet=2, area=3,
           areas=3, real=1, science=2, diet=2, being=2, doing=2, going=2, seeing=2, different=2, interest=2, family=2,
           several=2, evening=2, therefore=2, recipe=3)
WORD = re.compile(r"[A-Za-z0-9][A-Za-z0-9'’&]*")
STOP = re.compile(r"^#+ (source notes|endnotes|notes)\b", re.I)


def syllables(word):
    w = re.sub(r"[^a-z]", "", re.sub(r"['’]s$", "", word.lower()))
    if w in FIX:
        return FIX[w]
    if len(w) <= 3:
        return 1
    n = len(re.findall(r"[aeiouy]+", w))
    n -= bool(w.endswith("e") and not re.search(r"[^aeiouy]le$", w))
    n -= bool(re.search(r"[^aeiouytd]ed$", w))  # asked, called
    n -= bool(re.search(r"[^aeiouyscxz]es$", w) and not re.search(r"(sh|ch|g|l)es$", w))
    n -= bool(re.match(r"(some|every)(one|body|thing|where|times|day)", w))
    n += bool(re.search(r"(ia|io|iu|eo|ua|ying|uing|eing)(?!u)", w) and not re.search(r"(tion|sion|cial|tial|cian|cious|tious|gion|que|gua|qua)", w))
    return max(n, 1)


def sentences(text):
    text = re.sub(r"\b(Mr|Mrs|Ms|Dr|vs|etc|e\.g|i\.e|No)\.", r"\1", text)
    text = re.sub(r"(\d)\.(\d)", r"\1\2", text)
    return [s for s in re.split(r"(?<=[.?!])[\"”’)*_]*\s+", text) if re.search(r"[A-Za-z]", s)]


def grade(text):
    """(grade, words)"""
    s, w = sentences(text), WORD.findall(text)
    return (round(.39 * len(w) / len(s) + 11.8 * sum(map(syllables, w)) / len(w) - 15.59, 1), len(w)) if s and w else (0, 0)


def paragraphs(text):
    """(line number, the author's own words) for each paragraph"""
    front = False
    for n, line in enumerate(text.splitlines(), 1):
        s = line.strip()
        if s == "---" and (n == 1 or front):
            front = n == 1
            continue
        if STOP.match(s):
            return
        if front or not s or s[0] in "#|>[!`<" or s.startswith("---") or "____" in s:
            continue
        s = re.sub(r"^([-*]|\d+\.)\s+", "", s)
        s = re.sub(r"\[\[?([^\]|]*\|)?([^\]]*)\]?\]", r"\2", s)
        s = re.sub(r"[\"“][^\"“”]{12,}[\"”]", "", re.sub(r"[*_`]", "", s))
        if re.search(r"[.?!]", s):
            yield n, s


def report(path, top, limit):
    paras = list(paragraphs(path.read_text(encoding="utf-8")))
    total, words = grade(" ".join(p for _, p in paras))
    long = sorted(((grade(p)[0], n, p) for n, p in paras if len(WORD.findall(p)) >= 25), reverse=True)
    print(f"{path.name}: grade {total}, {words} words of the author's own, {sum(g > limit for g, _, _ in long)} of {len(long)} longer paragraphs over grade {limit:g}")
    for g, n, p in long[:top]:
        print(f"  {g:>5}  line {n}: {p[:160]}")


def selftest():
    assert grade("The cat sat on the mat. It was a big cat.")[0] < 2
    assert grade("Organizational visibility necessitates considerable experimentation.")[0] > 15
    draft = '---\ntitle: x\n---\n> change note.\n# Title\nI said yes. "This long quotation is left out of it." She left.\n| a | b |\n## Source notes\nNot counted.'
    assert [n for n, _ in paragraphs(draft)] == [6]
    assert "quotation" not in list(paragraphs(draft))[0][1]
    print("OK")


if __name__ == "__main__":
    args = sys.argv[1:]
    if "--selftest" in args:
        selftest()
        sys.exit()
    top = int(args.pop(args.index("--list") + 1)) if "--list" in args else 0
    limit = float(args.pop(args.index("--max") + 1)) if "--max" in args else 6
    files = [Path(a) for a in args if not a.startswith("--")]
    if not files:
        sys.exit(__doc__)
    for f in files:
        report(f, top, limit)
