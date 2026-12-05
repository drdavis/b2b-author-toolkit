"""Loop 3: where each idea, term, person and promise shows up across the book, and which
returns, early uses and missing closes need a fix.

Usage: python3 -I threads.py <book folder> [chapter] [--selftest]
Reads every table with a "Phrases" column in `01 Planning/Thread Map.md`, and the latest draft
of each chapter in `Drafts/` (`Preface vN.md`, `Ch00 vN.md` to `ChNN vN.md`). Only the printed
part counts: from the first "# " heading to "Source notes". Prints a grid (x = mentioned), then
one line for each thing to look at:
  EARLY       used before the chapter where it opens
  NOT OPENED  the chapter where it opens never mentions it
  REMIND      back after `Gap` (default 2) or more chapters without it, no reminder nearby
  UNCLOSED    the chapter where it closes never mentions it
  VARIANT     a wording the map says to avoid
  AHEAD       a pointer to a later chapter: check that chapter delivers it
With a chapter number, prints only that chapter's lines. A return with no flag isn't proof
the reader is reminded: the script only looks for reminder words.
"""
import re
import sys
import tempfile
from pathlib import Path

NUM = "one two three four five six seven eight nine ten eleven twelve thirteen".split()
REF = re.compile(r"\bchapters?\s+(\d+|" + "|".join(NUM) + r")\b", re.I)
CUE = re.compile(r"\b(remember|you met|we met|earlier|back in|back to|we saw|you saw|recall|at the start|"
                 r"where this book (?:started|began)|the introduction|the preface)\b", re.I)


def label(ch):
    return {-1: "Preface", 0: "Introduction"}.get(ch, f"Ch{ch}")


def key(s):
    s = (s or "").strip().lower()
    if s in ("", "all"):
        return None
    if s in ("p", "preface"):
        return -1
    if s in ("i", "intro", "introduction"):
        return 0
    return int(s)


def split(cell):
    return [p.strip() for p in (cell or "").split(";") if p.strip()]


def rx(phrases):
    """All-lowercase phrases match any case; a phrase with a capital (a name, WAVES) matches as written."""
    esc = [re.escape(p.replace("’", "'")).replace(r"\ ", r"\s+") for p in phrases]
    alts = "|".join(f"(?i:{e})" if p == p.lower() else e for p, e in zip(phrases, esc))
    return re.compile(r"\b(?:" + alts + r")(?:s|es|'s)?\b")


def paragraphs(text):
    """(first line number, text) for each printed paragraph."""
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


def read_map(root):
    rows, head = [], None
    for line in (root / "01 Planning" / "Thread Map.md").read_text(encoding="utf-8").split("\n"):
        if not line.startswith("|"):
            head = None
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if head is None:
            low = [c.lower() for c in cells]
            head = low if "phrases" in low else []
        elif head and not set("".join(cells)) <= set("-: "):
            rows.append(dict(zip(head, cells)))
    return rows


def latest(root):
    best = {}
    for p in (root / "Drafts").glob("*.md"):
        m = re.match(r"(Preface|Ch(\d\d)) v(\d+)\.md$", p.name)
        if m:
            ch, v = (-1 if m[1] == "Preface" else int(m[2])), int(m[3])
            if v > best.get(ch, (0,))[0]:
                best[ch] = (v, p)
    return {ch: paragraphs(p.read_text(encoding="utf-8")) for ch, (v, p) in sorted(best.items())}


def target(m):
    k = m[1].lower()
    return int(k) if k.isdigit() else NUM.index(k) + 1


def reminded(window, ch, extra):
    return bool(CUE.search(window) or (extra and extra.search(window))
                or any(target(m) < ch for m in REF.finditer(window)))


def report(rows, chs, only=None):
    order = sorted(chs)
    if not order:
        return ["no drafts in Drafts/ yet"]
    flags, grid = [], [" " * 30 + " ".join(f"{('P' if c < 0 else 'I' if c == 0 else c):>2}" for c in order)]
    for r in rows:
        name, phrases = r.get("thread", "?"), split(r.get("phrases"))
        if not phrases:
            continue
        pat = rx(phrases)
        hits = {ch: [(n, t) for n, t in chs[ch] if pat.search(t)] for ch in order}
        hits = {ch: h for ch, h in hits.items() if h}
        grid.append(name[:29].ljust(30) + " ".join(f"{'x' if c in hits else '.':>2}" for c in order))
        opens, closes = key(r.get("opens")), key(r.get("closes"))
        closes = order[-1] if closes is None else closes
        extra = rx(split(r.get("reminder words"))) if split(r.get("reminder words")) else None
        if opens is not None:
            flags += [(ch, f"EARLY       {name}: line {h[0][0]}, before it opens in {label(opens)}")
                      for ch, h in hits.items() if ch < opens]
            if opens in chs and opens not in hits:
                flags.append((opens, f"NOT OPENED  {name}: {label(opens)} never mentions it"))
        seen = sorted(hits)
        for a, b in zip(seen, seen[1:]):
            between = [c for c in order if a < c < b]
            if len(between) < int(r.get("gap") or 2):
                continue
            n, t = hits[b][0]
            i = chs[b].index((n, t))
            if not reminded(" ".join(x for _, x in chs[b][max(0, i - 1):i + 1]), b, extra):
                flags.append((b, f"REMIND      {name}: line {n}, back after {label(a)} "
                                 f"({len(between)} chapters without it), no reminder nearby"))
        if closes in chs and closes not in hits:
            flags.append((closes, f"UNCLOSED    {name}: {label(closes)} never mentions it"))
        if split(r.get("not")):
            bad = rx(split(r.get("not")))
            flags += [(ch, f"VARIANT     {name}: line {n}, \"{m[0]}\" (the map's wording: {phrases[0]})")
                      for ch in order for n, t in chs[ch] for m in [bad.search(t)] if m]
    for ch in order:
        ahead = {}
        for n, t in chs[ch]:
            for tg in {target(m) for m in REF.finditer(t)}:
                if tg > ch:
                    ahead.setdefault(tg, []).append(str(n))
        flags += [(ch, f"AHEAD       {label(tg)} (line {', '.join(ns)}): check it delivers"
                       + ("" if tg in chs else " (no draft yet)")) for tg, ns in sorted(ahead.items())]
    out = [] if only is not None else grid + [""]
    for ch in order:
        mine = [f for c, f in flags if c == ch]
        if mine and (only is None or ch == only):
            out += [f"{label(ch)}:"] + ["  " + f for f in mine]
    return out


def selftest():
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        (root / "01 Planning").mkdir()
        (root / "Drafts").mkdir()
        (root / "01 Planning" / "Thread Map.md").write_text(
            "| Thread | Opens | Closes | Phrases | Reminder words | Not | Gap |\n| --- | --- | --- | --- | --- | --- | --- |\n"
            "| The cliff | 1 | 4 | referral cliff | when referrals | referral drop | |\n"
            "| Ladder | 1 | 4 | ladder | | | |\n"
            "| Promise | 2 | 4 | the chain | | | |\n| Rich | 1 | 1 | Rich | | | |\n", encoding="utf-8")
        for ch, body in {0: "A referral drop, and the referral cliff.", 1: "The referral cliff. The Ladder. Rich said so.",
                         2: "The chain. More in Chapter 4.", 3: "A rich idea.",
                         4: "The referral cliff again.\n\nRemember the Ladder from Chapter 1."}.items():
            (root / "Drafts" / f"Ch{ch:02d} v1.md").write_text(f"---\nx: 1\n---\n> note\n\n# C{ch}\n\n{body}\n",
                                                                encoding="utf-8")
        text = "\n".join(report(read_map(root), latest(root)))
        for want in ["EARLY       The cliff", "VARIANT     The cliff", "AHEAD       Ch4 (line 8)",
                     "REMIND      The cliff", "UNCLOSED    Promise"]:
            assert want in text, (want, text)
        assert "REMIND      Ladder" not in text and "note" not in text, text
        assert next(l for l in text.split("\n") if l.startswith("Rich")).split() == ["Rich", ".", "x", ".", ".", "."], text
        assert report(read_map(root), latest(root), only=2) == ["Ch2:", "  AHEAD       Ch4 (line 8): check it delivers"]
    print("selftest ok")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--selftest"]
    if "--selftest" in sys.argv:
        selftest()
    else:
        root = Path(args[0])
        print("\n".join(report(read_map(root), latest(root), int(args[1]) if len(args) > 1 else None)))
