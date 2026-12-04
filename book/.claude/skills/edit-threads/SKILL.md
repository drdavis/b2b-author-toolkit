---
name: edit-threads
description: Editing loop 3 of 3. Across the whole book, checks every idea opened is closed, and that an idea coming back chapters later reminds the reader
argument-hint: "[chapter number, or blank for the whole book]"
disable-model-invocation: true
---

Before anything else, read `00 Start Here.md`, `01 Planning/Decisions.md`, `01 Planning/Book Status.md` and the last five lines of `01 Planning/Session Log.md`. Follow every rule in CLAUDE.md. Do this one job only.

Job: loop 3 of the three editing loops, across the book (or, with a chapter number, for that chapter only). Loops 1 and 2 work inside one chapter. This one works between chapters, on three questions:
- Is every idea the book opens well explained where it opens, and closed by the end?
- When an idea from Chapter 3 comes back in Chapter 6, does Chapter 6 remind the reader what it is? Without that, they'll miss the point.
- Does every promise ("more on this in Chapter 9") get kept?

1. **The map.** `01 Planning/Thread Map.md` lists every idea, term, person, promise and question the book opens: where it opens, where it closes, the phrases that mark it, reminder words, wordings to avoid, and how many chapters it can go unmentioned before a return needs a reminder. Add a row for anything you meet in this run that's missing, and fix any row the drafts show is wrong. A person is a thread too: after a gap, they need their role again.
2. **Scan.** Run `python3 -I .claude/skills/edit-threads/threads.py "$PWD" $ARGUMENTS`. It prints a grid of where each thread appears, then lines to look at: EARLY (used before it's explained), NOT OPENED, REMIND (back after a gap with no reminder nearby), UNCLOSED, VARIANT (a different name for the same thing) and AHEAD (a pointer to a later chapter). `--selftest` proves it still works.
3. **Read each line before you fix it.** Open the paragraph the line names. The script finds words, not meaning: a REMIND may already be covered by the sentence before, and a passing mention may need no reminder. Fix only what a reader would actually miss.
   - REMIND: one short reminder where the idea comes back, in the author's voice: what it is, in a clause, and where it came from ("the pricing floor from Chapter 2, the number below which you don't take the work"). One line, never a recap paragraph.
   - EARLY: a short gloss and a pointer ahead ("more on it in Chapter 5"), or move the use after the explanation, or change the row's Opens.
   - NOT OPENED: the explanation is missing, or it's somewhere else; fix the draft or the row.
   - UNCLOSED: close it where the row says (often the Conclusion bringing it back), or change Closes if the book really finishes it earlier.
   - VARIANT: use the map's wording.
   - AHEAD: open the chapter it points to and check that it delivers. If not, fix the promise or the later chapter.
   Then read the Changes blocks for "Left hanging" lists from loop 1 and close each question, or say why it stays open.
4. **Save** one new version for each chapter you change (never overwrite), with `> **Changes from vN** (loop 3, threads, DATE; not for print)` and one line per fix. Chapters locked in Decisions get no version: their fixes go in `01 Planning/Parking Lot.md`. Keep every quote, number and story fact as it is. Run `ai_tells.py` on each new version, and run the scan again until every line left is one you've read and decided to keep. Note those in the row's Notes column so the next run knows.

When finished, update `01 Planning/Book Status.md` and `00 Start Here.md`, and add one line to `01 Planning/Session Log.md`. Then tell the author in three lines or fewer how many reminders, closes and promises you fixed, and which chapters have new versions.
