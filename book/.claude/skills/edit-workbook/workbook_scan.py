#!/usr/bin/env python3
"""Workbook scan: lists every field a workbook page asks the reader to fill in, with hints.

Usage: workbook_scan.py <folder> <file> [--all]
       workbook_scan.py --selftest

Workbook parts are sections whose heading names one (This week, Workbook Page, worksheet,
self-check, My Chain, scorecard, exercise, fill-in, your map). With --all the whole printed
text counts (for a file that is all workbook, such as a workshop workbook).
Fields: blank lines (____), checkboxes, empty table cells, and lines that ask the reader to
write, list, mark, count or score. Hints, not orders: a person reads every page.
"""
import re, sys, pathlib

PART = re.compile(r"this week|workbook|worksheet|self-check|my chain|scorecard|exercise|fill[- ]in|your map", re.I)
BLANK = re.compile(r"_{4,}")
BOX = re.compile(r"☐|\[ \]")
ASK = re.compile(r"^(?:\d+[.)]\s*|[-*]\s*)?(?:\*\*[^*]+\*\*\s*)?(write|list|note|mark|jot|fill in|circle|score|rate|count|add up|draw|answer|pick|sort|tick|check off)\b", re.I)
EXAMPLE = re.compile(r"for example|e\.g\.|such as|filled in|like this|here is|here's|sample|'s,|’s,", re.I)
TIME = re.compile(r"\b\d+\s*(?:-|to)?\s*\d*\s*minutes?\b|\bminutes?\b|\ban hour\b|\bhours?\b", re.I)
NEXT = re.compile(r"chapter \d+|chapter (one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve)|you'll (use|come back|need|bring)|keep (it|this|the|your)|day 90|next (week|month)|bring (it|this)|the closing", re.I)

def strip(line):
    return re.sub(r"^\s*>\s?", "", line).rstrip("\n")

def printed(lines):
    """(start, end) line indexes of the printed text: first '# ' heading to 'Source notes'."""
    s = next((i for i, l in enumerate(lines) if re.match(r"#\s", strip(l))), 0)
    e = next((i for i, l in enumerate(lines) if re.match(r"#+\s*source notes", strip(l), re.I)), len(lines))
    return s, e

def parts(lines, whole):
    """(heading, start, end) for each workbook part; a part ends at the next heading of its level or higher."""
    s, e = printed(lines)
    if whole:
        return [("(whole file)", s, e)]
    out, cur = [], None
    for i in range(s, e):
        m = re.match(r"(#+)\s+(.*)", strip(lines[i]))
        if not m:
            continue
        level = len(m.group(1))
        if cur and level <= cur[2]:
            out.append((cur[0], cur[1], i)); cur = None
        if not cur and PART.search(m.group(2)):
            cur = (m.group(2).strip(), i, level)
    if cur:
        out.append((cur[0], cur[1], e))
    return out

def scan_part(lines, a, b):
    fields, flags, text = [], [], []
    header = None
    for i in range(a + 1, b):
        l = strip(lines[i]); text.append(l)
        n = i + 1
        if l.startswith("|"):
            cells = [c.strip() for c in l.strip().strip("|").split("|")]
            if set("".join(cells)) <= set("-: "):
                continue
            if header is None:
                header = cells
                for k, c in enumerate(cells):
                    if not c:
                        flags.append(f"EMPTY HEADER  line {n}: column {k + 1} has no heading")
                continue
            for k, c in enumerate(cells):
                if not c or BOX.fullmatch(c) or BLANK.fullmatch(c):
                    lab = header[k] if k < len(header) else ""
                    fields.append((n, f"table cell, column '{lab or '?'}', row '{cells[0][:40]}'"))
            continue
        header = None
        if BLANK.search(l):
            lab = re.sub(r"[*_#>|]", " ", BLANK.split(l)[0]).strip(" :")
            fields.append((n, f"blank: '{lab[:60]}'" if lab else "blank with no label"))
            if len(lab.split()) < 1:
                flags.append(f"NO LABEL      line {n}: a blank with nothing saying what goes there")
        elif BOX.search(l):
            fields.append((n, f"checkbox: '{re.sub(r'[*☐]|\[ \]', '', l).strip()[:60]}'"))
        elif ASK.search(l) or (re.match(r"\s*\d+[.)]\s", l) and l.rstrip().endswith("?")):
            fields.append((n, f"asks: '{re.sub(r'[*]', '', l).strip()[:60]}'"))
    body = "\n".join(text)
    asks = sum(1 for _, f in fields if f.startswith("asks"))
    spaces = sum(1 for _, f in fields if f.startswith(("blank", "table")))   # a checkbox is not room to write
    if asks and not spaces and not re.search(r"notebook|journal|sheet of paper|on the back|in the margin|(space|lines) below", body, re.I):
        flags.append(f"NO SPACE      {asks} ask(s) to write, list or answer, but no blank line or table to write in, and no word on where to write")
    if fields and not EXAMPLE.search(body):
        flags.append("NO EXAMPLE    no filled-in example or 'for example' in this part")
    if fields and not TIME.search(body):
        flags.append("NO TIME       no time given for this part")
    if fields and not NEXT.search(body):
        flags.append("NO NEXT USE   nothing says where the answers go next")
    return fields, flags

def report(path, whole=False):
    lines = pathlib.Path(path).read_text().splitlines()
    found = parts(lines, whole)
    if not found:
        return [f"{pathlib.Path(path).name}: no workbook parts found (use --all for a file that is all workbook)"]
    out = [f"{pathlib.Path(path).name}: {len(found)} workbook part(s)"]
    for h, a, b in found:
        fields, flags = scan_part(lines, a, b)
        out.append(f"\n## {h} (line {a + 1}): {len(fields)} field(s)")
        out += [f"  line {n}: {f}" for n, f in fields]
        out += [f"  {f}" for f in flags]
    return out

def selftest():
    import tempfile, os
    sample = """---
x: 1
---
# Chapter 9. Test

Some prose. Write a letter to nobody.

## This week

1. Write down your last ten clients.
2. Who sent each one?

| Date | Run 1 | |
| --- | --- | --- |
| Who to hire | | ☐ |

What I expected: ________________
________________

## The prompt

Write three questions.

> ## Workbook Page 9: Test
>
> **Where Are You?**
>
> 1. What did you try?
> 2. List three tactics.
>
> ☐ I did it. You'll bring this to Chapter 12. For example, Dana's list. About 15 minutes.

## Source notes

Write nothing here ____
"""
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as f:
        f.write(sample); p = f.name
    r = "\n".join(report(p)); os.unlink(p)
    assert "2 workbook part(s)" in r, r
    assert "## This week (line 8): 6 field(s)" in r, r
    assert "EMPTY HEADER  line 13: column 3" in r, r
    assert "NO LABEL      line 18" in r, r
    assert "blank: 'What I expected'" in r, r
    assert "NO EXAMPLE" in r and "NO TIME" in r and "NO NEXT USE" in r, r
    assert "The prompt" not in r and "Write a letter" not in r and "Write nothing" not in r, r
    wb = r.split("## Workbook Page 9: Test")[1]
    assert "3 field(s)" in wb and "NO SPACE" in wb and "NO EXAMPLE" not in wb, wb
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as f:
        f.write("# Workbook\n\n1. List your buyers.\n2. Who refers you?\n"); p = f.name
    r2 = "\n".join(report(p, whole=True)); os.unlink(p)
    assert "(whole file)" in r2 and "NO SPACE" in r2, r2
    print("selftest ok")

if __name__ == "__main__":
    if sys.argv[1:2] == ["--selftest"]:
        selftest(); sys.exit()
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    folder, file = pathlib.Path(sys.argv[1]), sys.argv[2]
    p = pathlib.Path(file) if pathlib.Path(file).is_absolute() else folder / file
    print("\n".join(report(p, "--all" in sys.argv)))
