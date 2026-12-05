---
name: edit-threads
description: Editing loop 3 of 3 for the fable. Across the story, checks every thread planted pays off, and that a thread coming back chapters later reminds the reader
argument-hint: "[chapter number, or blank for the whole fable]"
disable-model-invocation: true
---

Read CLAUDE.md and follow every rule there. Do this one job only.

Job: loop 3 of the three editing loops, across the fable (or, with a chapter number, for that chapter only). Loops 1 and 2 work inside one chapter. This one works between chapters:
- Does every thread planted pay off, and does every payoff have its plant?
- When a thread from Chapter 3 comes back in Chapter 6, does Chapter 6 remind the reader what it is? Without that, they'll miss the point.
- Does each idea of the method come back where the Chapter Map says, in the manuscript's words?

1. **Scan.** Run `python3 -I .claude/skills/check-threads/check_threads.py "$PWD"` (threads due but missing from a draft, links with no note), then `python3 -I .claude/skills/edit-threads/thread_gaps.py "$PWD" $ARGUMENTS`. The second prints a grid of where each thread appears (x in the draft, ! due there but missing), then REMIND (back after a gap of two or more chapters; a note's `gap:` changes that), UNPAID (every chapter it's due in is drafted, and its status isn't "paid off") and UNPLANTED (used before the chapter where it's planted). `--selftest` proves it still works.
2. **Read each line before you fix it.** Open the draft where the line points. The scripts read the `threads:` property, not the story: a REMIND may already be covered by the line before.
   - REMIND: if the reader would need to remember it from chapters back, add one reminder beat: a character recalls it in a line, the prop comes back with what it meant, a name comes with who they are. One beat, never a recap, and within the note's Rule on how often a refrain can come.
   - UNPAID: pay it off in the chapter it's due, or move `due:` and say why in the note's Plan. When it's paid off, set `status: paid off`. Many UNPAID lines are only a status nobody updated: read the last due chapter, and if it pays off, just fix the status.
   - UNPLANTED: plant it in an earlier chapter (a new version of that chapter), or correct `planted:`.
   - Setups with no note: read the "Left hanging" lists in the drafts' opening notes and the last scene of each chapter for anything given weight (a promise, an object, a question). Give each a note from `Fable - Thread Template.md`, or pay it off.
   - The method: each idea in `Fable - Concepts.md` appears where `Fable - Chapter Map.md` puts it, in the manuscript's exact words, and when it returns after a gap the story says what it means.
3. **Save** one new version for each chapter you change (never overwrite), opening with the usual short note: the date, "Loop 3, threads", one line per fix. Add a line to each thread note you touch under "What the reader knows so far". Run the AI-tells scan on each new version and both scripts again, until every line left is one you've read and kept; say why in that note's Plan.

When finished, update Fable - Start Here. Then tell the author in three lines or fewer how many reminder beats, payoffs and plants you fixed, and which chapters have new versions.
