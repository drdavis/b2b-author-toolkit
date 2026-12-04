"""Loop 2: where a draft could say the same thing in fewer words.

Usage: python3 -I brevity.py <book folder> <draft> [--selftest]
Reads only the printed part (from the first "# " heading to "Source notes") and prints its word
count, then sentences over 35 words, paragraphs over 150 words, and four-word phrases used three
or more times. Blockquotes and tables count toward the words but are never flagged: nothing is
cut inside a quote. These are places to look, not orders: a refrain kept on purpose stays.
"""
import re
import sys
from collections import Counter
from pathlib import Path


def paragraphs(text):
    """(first line number, text) for each printed paragraph. Same rule as threads.py."""
    lines = text.replace("’", "'").split("\n")
    start = 0
    if lines and lines[0].strip() == "---":
        start = next((i + 1 for i in range(1, len(lines)) if lines[i].strip() == "---"), 0)
    first = next((i for i in range(start, len(lines)) if lines[i].startswith("# ")), start)
    out, buf, at = [], [], 0
    for i in range(first, len(lines)):
        if re.match(r"^##+\s+Source notes", lines[i], re.I):
            break
        if lines[i].strip():
            at = at if buf else i + 1
            buf.append(lines[i])
        elif buf:
            out.append((at, " ".join(buf)))
            buf = []
    return out + ([(at, " ".join(buf))] if buf else [])


def words(s):
    return re.findall(r"[A-Za-z0-9']+", s)


def scan(text):
    paras = paragraphs(text)
    out = [f"words {sum(len(words(p)) for _, p in paras)}"]
    grams, where = Counter(), {}
    for n, p in paras:
        if p.startswith((">", "#", "|")):
            continue
        w = words(p)
        if len(w) > 150:
            out.append(f"LONG PARAGRAPH ({len(w)} words) line {n}: {' '.join(w[:8])}...")
        for s in re.split(r"(?<=[.?!])\s+", p):
            if len(words(s)) > 35:
                out.append(f"LONG SENTENCE ({len(words(s))} words) line {n}: {' '.join(words(s)[:8])}...")
        low = [x.lower() for x in w]
        for i in range(len(low) - 3):
            g = " ".join(low[i:i + 4])
            grams[g] += 1
            where.setdefault(g, set()).add(n)
    out += [f"REPEATED x{c} \"{g}\" lines {', '.join(map(str, sorted(where[g])))}"
            for g, c in grams.most_common(15) if c >= 3]
    return out


def selftest():
    long = " ".join(["word"] * 40) + "."
    text = ("---\nwords: 9\n---\n> Changes, not for print.\n\n# Chapter\n\n"
            f"The right buyers can find you. {long}\n\nSo the right buyers can trust you.\n\n"
            "> The right buyers can quote this.\n\nAnd the right buyers can call.\n\n## Source notes\n\nThe right buyers can.\n")
    out = scan(text)
    assert out[0] == "words 66", out
    assert any(o.startswith("LONG SENTENCE (40 words) line 8") for o in out), out
    assert 'REPEATED x3 "the right buyers can" lines 8, 10, 14' in out, out
    print("selftest ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    else:
        print("\n".join(scan((Path(sys.argv[1]) / sys.argv[2]).read_text(encoding="utf-8"))))
