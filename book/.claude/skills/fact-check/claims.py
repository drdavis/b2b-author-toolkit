"""List every sentence in a file that could be a checkable fact, so a fact check can't skip one.

Run:  python3 -I .claude/skills/fact-check/claims.py "<file>" [--json]
      python3 -I .claude/skills/fact-check/claims.py --selftest

Reads .md, .txt, .html and .pdf (pdf needs poppler's pdftotext). For .md drafts it reads only what prints:
front matter, the not-for-print notes above the first heading, and everything from "Source notes" on are left out.
Prints one row per sentence:  C003 | line 84 | num,year | sentence
Tags: num (a figure), year, date, research (study, survey, according to ...), who (a named person or firm near a fact word).
ponytail: word-level guess at what is checkable. It over-lists on purpose. The checker still reads the whole file.
"""
import html, json, re, subprocess, sys
from pathlib import Path

MONTH = r"(?:January|February|March|April|May|June|July|August|September|October|November|December)"
TAGS = {
    "num": re.compile(r"\$?\b\d[\d,]*(?:\.\d+)?\s?(?:%|percent\b|million\b|billion\b|thousand\b|x\b)?|\b(?:half|a third|two-thirds|a quarter|three-quarters|one in (?:two|three|four|five|six|seven|eight|nine|ten))\b", re.I),
    "year": re.compile(r"\b(?:19|20)\d{2}\b"),
    "date": re.compile(MONTH + r"\s+\d{1,2}\b"),
    "research": re.compile(r"\b(?:stud(?:y|ies)|survey(?:s|ed)?|research(?:ers)?|report(?:s|ed)?|poll|data show|according to|found that|analysis|experiment|academ\w+|journal|Gartner|Forrester|Harvard|Stanford|McKinsey|Pew|Nielsen)\b", re.I),
    "who": re.compile(r"\b(?:founder of|CEO of|CFO of|author of|host of|professor|wrote|invented|founded|launched|coined|acquired|based in|went public)\b", re.I),
}
SKIP_MD = re.compile(r"^\s*(?:\[\w+:|!\[|```)")


def read(path):
    p = Path(path)
    if p.suffix.lower() == ".pdf":
        return subprocess.run(["pdftotext", "-layout", str(p), "-"], capture_output=True, text=True, check=True).stdout
    text = p.read_text(encoding="utf8", errors="replace")
    if p.suffix.lower() in {".html", ".htm"}:
        text = re.sub(r"(?is)<(script|style).*?</\1>", " ", text)
        text = re.sub(r"(?i)<(?:/p|/li|/td|/th|/h\d|br)[^>]*>", "\n", text)
        text = html.unescape(re.sub(r"<[^>]+>", " ", text))
    return text


def printed_lines(path):
    """(line number, text) for the part of the file that prints."""
    lines = read(path).split("\n")
    if Path(path).suffix.lower() != ".md":
        return [(i + 1, l) for i, l in enumerate(lines) if l.strip()]
    start = 0
    if lines and lines[0].strip() == "---":
        start = next((i + 1 for i in range(1, len(lines)) if lines[i].strip() == "---"), 0)
    first_h = next((i for i in range(start, len(lines)) if lines[i].startswith("# ")), None)
    out, body = [], first_h is None
    for i in range(start, len(lines)):
        l = lines[i]
        if first_h is not None and i >= first_h:
            body = True
        if re.match(r"^##+\s+Source notes", l):
            break
        if body and l.strip() and not SKIP_MD.match(l):
            out.append((i + 1, l))
    return out


def sentences(line):
    s = re.sub(r"[*_`>#|]+", " ", line).strip()
    return [x.strip() for x in re.split(r"(?<=[.!?])\s+(?=[\"“A-Z\[])", s) if x.strip()]


def claims(path):
    rows = []
    for n, l in printed_lines(path):
        for s in sentences(l):
            tags = [k for k, rx in TAGS.items() if rx.search(s)]
            if tags and not (tags == ["num"] and re.fullmatch(r"\W*\d+\W*", s)):
                rows.append({"line": n, "tags": tags, "text": s})
    for i, r in enumerate(rows, 1):
        r["id"] = f"C{i:03d}"
    return rows


def selftest():
    import tempfile
    md = "---\nx: 1\n---\n> **Changes**: 99 percent\n\n# Title\n\nPlain words here.\n\nA survey of 1,028 buyers in 2023 found that 0.7% skip it.\nAcme, founded in 1999, is based in Ohio.\n\n## Source notes (not for print)\n\nBig number 42 million.\n"
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "a.md"; f.write_text(md)
        r = claims(f); texts = " ".join(x["text"] for x in r)
        assert len(r) == 2 and "99 percent" not in texts and "42" not in texts and "Plain words" not in texts, r
        assert "research" in r[0]["tags"] and "year" in r[0]["tags"] and "who" in r[1]["tags"], r
        h = Path(d) / "b.html"; h.write_text("<style>p{color:1}</style><p>Sales rose 12% in May 2026.</p><p>No fact.</p>")
        assert len(claims(h)) == 1, claims(h)
    print("claims selftest ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    else:
        target = next(a for a in sys.argv[1:] if not a.startswith("--"))
        rows = claims(target)
        if "--json" in sys.argv:
            print(json.dumps(rows, ensure_ascii=False, indent=1))
        else:
            for r in rows:
                print(f"{r['id']} | line {r['line']} | {','.join(r['tags'])} | {r['text']}")
            print(f"{len(rows)} checkable sentences in {target}")
