"""Loop 3 for a fable: where each story thread shows up, which returns need a reminder beat,
and which threads never pay off.

Usage: python3 -I thread_gaps.py <fable folder> [chapter] [--selftest]
Reads `planted:`, `due: [..]`, `status:` and an optional `gap:` in Threads/*.md, and the
`threads:` links in the latest draft of each chapter in Drafts/ (`chapter:` and `version:` in
the front matter; `chapter: closing` counts as last). Prints a grid (x = in the draft, ! = due
there but not in it, . = neither), then one line for each thing to look at:
  REMIND     back after `gap` (default 2) or more chapters away: read the draft and check the
             reader gets a reminder beat
  UNPAID     every chapter it's due in is drafted, and its status still isn't "paid off"
  UNPLANTED  in a draft before the chapter where it's planted
check_threads.py covers the rest: due but missing from a draft, and links with no note.
"""
import re
import sys
import tempfile
from pathlib import Path

CLOSING = 99


def front(p):
    text = p.read_text(encoding="utf-8")
    parts = text.split("---", 2)
    return parts[1] if text.startswith("---") and len(parts) == 3 else ""


def label(ch):
    return "Closing" if ch == CLOSING else f"Ch{ch}"


def notes(root):
    out = {}
    for p in sorted((root / "Threads").glob("*.md")):
        fm = front(p)
        planted = re.search(r"^planted: *(\d+)", fm, re.M)
        if not planted:
            continue  # a README, or a note that isn't a thread yet
        due = re.search(r"^due: *\[(.*?)\]", fm, re.M)
        status = re.search(r"^status: *(.+?) *$", fm, re.M)
        gap = re.search(r"^gap: *(\d+)", fm, re.M)
        out[p.stem] = {"planted": int(planted[1]),
                       "due": {int(n) for n in re.findall(r"\d+", due[1] if due else "")},
                       "status": status[1].lower() if status else "open",
                       "gap": int(gap[1]) if gap else 2}
    return out


def drafts(root):
    latest = {}
    for p in (root / "Drafts").glob("*.md"):
        fm = front(p)
        ch = re.search(r"^chapter: *(\d+|closing) *$", fm, re.M | re.I)
        if not ch:
            continue
        ch = CLOSING if ch[1].lower() == "closing" else int(ch[1])
        v = re.search(r"^version: *(\d+)", fm, re.M)
        v = int(v[1]) if v else 1
        block = re.search(r"^threads:(.*(?:\n[ \t]+-.*)*)", fm, re.M)
        if v > latest.get(ch, (0,))[0]:
            latest[ch] = (v, p, set(re.findall(r"\[\[([^\]|#]+)", block[1] if block else "")))
    return latest


def report(ts, latest, only=None):
    order = sorted(latest)
    grid = [" " * 34 + " ".join(f"{('C' if c == CLOSING else c):>2}" for c in order)]
    flags = []
    for name, t in ts.items():
        short = name.replace("Thread - ", "")
        seen = [c for c in order if name in latest[c][2]]
        want = t["due"] | {t["planted"]}
        grid.append(short[:33].ljust(34) + " ".join(
            f"{'x' if c in seen else '!' if c in want else '.':>2}" for c in order))
        for a, b in zip(seen, seen[1:]):
            between = [c for c in order if a < c < b]
            if len(between) >= t["gap"]:
                flags.append((b, f"REMIND     {short}: back after {label(a)} ({len(between)} chapters away); "
                                 f"check {latest[b][1].stem} gives the reader a reminder beat"))
        if t["status"] != "paid off" and want <= set(order):
            flags.append((max(want), f"UNPAID     {short}: due last in {label(max(want))}, status still {t['status']}"))
        flags += [(c, f"UNPLANTED  {short}: in {label(c)}, before it's planted in {label(t['planted'])}")
                  for c in seen if c < t["planted"]]
    out = [] if only is not None else grid + [""]
    for ch in order:
        mine = [f for c, f in flags if c == ch]
        if mine and (only is None or ch == only):
            out += [f"{label(ch)}:"] + ["  " + f for f in mine]
    return out


def selftest():
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        (root / "Threads").mkdir()
        (root / "Drafts").mkdir()
        for name, fm in {"Thread - Bucket": "planted: 1\ndue: [4]\nstatus: open",
                         "Thread - Card": "planted: 2\ndue: [3]\nstatus: paid off",
                         "Thread - Map": "planted: 3\ndue: []\nstatus: open\ngap: 5"}.items():
            (root / "Threads" / f"{name}.md").write_text(f"---\n{fm}\n---\n# {name}\n", encoding="utf-8")
        for ch, links in {1: ["Bucket", "Map"], 2: ["Card"], 3: ["Card"], 4: ["Bucket", "Map"], "closing": []}.items():
            body = "".join(f'\n  - "[[Thread - {l}]]"' for l in links)
            (root / "Drafts" / f"Fable Ch{ch} v1.md").write_text(
                f"---\nchapter: {ch}\nversion: 1\nthreads:{body}\n---\nText.\n", encoding="utf-8")
        (root / "Drafts" / "Fable Ch4 v2.md").write_text(
            '---\nchapter: 4\nversion: 2\nthreads:\n  - "[[Thread - Bucket]]"\n  - "[[Thread - Map]]"\n---\n', encoding="utf-8")
        text = "\n".join(report(notes(root), drafts(root)))
        for want in ["REMIND     Bucket: back after Ch1 (2 chapters away); check Fable Ch4 v2",
                     "UNPAID     Bucket: due last in Ch4, status still open",
                     "UNPLANTED  Map: in Ch1, before it's planted in Ch3"]:
            assert want in text, (want, text)
        assert "REMIND     Map" not in text and "UNPAID     Card" not in text, text
        assert "Map" in text.split("\n")[3] and text.split("\n")[3].split()[1:] == ["x", ".", "!", "x", "."], text
        assert report(notes(root), drafts(root), only=3) == ["Ch3:", "  UNPAID     Map: due last in Ch3, status still open"]
    print("selftest ok")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--selftest"]
    if "--selftest" in sys.argv:
        selftest()
    else:
        root = Path(args[0])
        print("\n".join(report(notes(root), drafts(root), int(args[1]) if len(args) > 1 else None)))
