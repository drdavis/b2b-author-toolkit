"""List the story threads due in a fable chapter, and what its latest draft leaves out.

Usage: python3 -I .claude/skills/check-threads/check_threads.py "$PWD" [chapter] [--selftest]
With no chapter, checks every drafted chapter. Reads `planted:` and `due: [..]` in Threads/*.md,
and `chapter:`, `version:` and the `threads:` links in Drafts/*.md. Drafts whose chapter is not a
number (a closing, other back matter) are skipped, and so are notes with no front matter.
"""
import re
import sys
from pathlib import Path


def front(p):
    text = p.read_text(encoding="utf-8")
    parts = text.split("---", 2)
    return parts[1] if text.startswith("---") and len(parts) == 3 else ""


def threads_due(root):
    threads = {}
    for p in sorted((root / "Threads").glob("*.md")):
        fm = front(p)
        planted = re.search(r"^planted: *(\d+)", fm, re.M)
        if not planted:
            continue  # README or a note that isn't a thread yet
        due = re.search(r"^due: *\[(.*?)\]", fm, re.M)
        threads[p.stem] = {int(planted[1])} | {int(n) for n in re.findall(r"\d+", due[1] if due else "")}
    return threads


def latest_drafts(root):
    latest = {}
    for p in (root / "Drafts").glob("*.md"):
        fm = front(p)
        ch = re.search(r"^chapter: *(\d+) *$", fm, re.M)
        if not ch:
            continue  # back matter has no chapter number
        v = re.search(r"^version: *(\d+)", fm, re.M)
        v = int(v[1]) if v else 1
        block = re.search(r"^threads:(.*(?:\n[ \t]+-.*)*)", fm, re.M)
        used = set(re.findall(r"\[\[([^\]|#]+)", block[1] if block else ""))
        if v > latest.get(int(ch[1]), (0,))[0]:
            latest[int(ch[1])] = (v, p, used)
    return latest


def report(root, chapter=None):
    threads, latest = threads_due(root), latest_drafts(root)
    out = []
    for ch in [chapter] if chapter else sorted(latest):
        due = {t for t, chs in threads.items() if ch in chs}
        out.append(f"Chapter {ch}: {len(due)} due")
        if ch not in latest:
            out += [f"  due      {t}" for t in sorted(due)]
            continue
        _, p, used = latest[ch]
        out.append(f"  draft    {p.stem}")
        found = [f"  MISSING  {t}" for t in sorted(due - used)]
        found += [f"  NO NOTE  {t}" for t in sorted(used - set(threads))]
        found += [f"  extra    {t} (add {ch} to its due list)" for t in sorted((used & set(threads)) - due)]
        out += found or ["  ok"]
    return out


def selftest():
    import tempfile
    root = Path(tempfile.mkdtemp())
    (root / "Threads").mkdir()
    (root / "Drafts").mkdir()
    def note(path, fm):
        (root / path).write_text(f"---\n{fm}\n---\nBody text --- with a rule in it.\n", encoding="utf-8")
    note("Threads/Thread - A.md", "planted: 1\ndue: [3]\nstatus: open")
    note("Threads/Thread - B.md", "planted: 2\ndue: [3, 5]\nstatus: open")
    note("Threads/Thread - C.md", "planted: 3\ndue: []\nstatus: open")
    note("Threads/Thread - E.md", "planted: 1\ndue: [2]\nstatus: paid off")
    (root / "Threads/README.md").write_text("One note per thread.\n", encoding="utf-8")
    links = lambda *ts: "threads:\n" + "\n".join(f'  - "[[Thread - {t}]]"' for t in ts)
    note("Drafts/Fable Ch03 v9.md", "chapter: 3\nversion: 9\n" + links("A", "B", "C"))
    note("Drafts/Fable Ch03 v10.md", 'up: "[[Fable - Start Here]]"\nchapter: 3\nversion: 10\n' + links("A", "D", "E|the e thread"))
    note("Drafts/Fable Ch04 v1.md", "chapter: 4\nversion: 1\nthreads: []")
    note("Drafts/Fable Closing v1.md", "chapter: closing\nversion: 1\n" + links("Z"))
    (root / "Drafts/README.md").write_text("Drafts go here.\n", encoding="utf-8")
    assert report(root, 3) == [
        "Chapter 3: 3 due", "  draft    Fable Ch03 v10",
        "  MISSING  Thread - B", "  MISSING  Thread - C",
        "  NO NOTE  Thread - D", "  extra    Thread - E (add 3 to its due list)"], report(root, 3)
    assert report(root, 5) == ["Chapter 5: 1 due", "  due      Thread - B"], report(root, 5)
    assert report(root)[-2:] == ["  draft    Fable Ch04 v1", "  ok"], report(root)
    assert [line for line in report(root) if line.startswith("Chapter")] == ["Chapter 3: 3 due", "Chapter 4: 0 due"]
    print("selftest ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
        sys.exit()
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
    print("\n".join(report(root, int(sys.argv[2]) if len(sys.argv) > 2 else None)))
