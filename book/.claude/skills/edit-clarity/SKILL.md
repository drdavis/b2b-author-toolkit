---
name: edit-clarity
description: Editing loop 1 of 3. A cold read finds where a chapter's idea got lost on the page; a new version adds the clarity it needs
argument-hint: [chapter number]
disable-model-invocation: true
---

Before anything else, read `00 Start Here.md`, `01 Planning/Decisions.md`, `01 Planning/Book Status.md` and the last five lines of `01 Planning/Session Log.md`. Follow every rule in CLAUDE.md. Do this one job only.

Job: loop 1 of the three editing loops (clarity, then brevity, then threads; see `01 Planning/How We Write This Book.md`) on the latest draft of Chapter **$ARGUMENTS**. The question is whether a reader understands it easily, or whether something got lost between the idea and the page. This loop adds clarity. Cutting is loop 2.

1. **The idea as planned.** Read the chapter's block in `Book Blueprint.md` (from its `### ChN.` heading to the next) and the `## Brief` of its note in `Chapters/`. Write down for yourself, one sentence each: the chapter's idea, and what the reader does this week.
2. **The cold read.** Hand the **cold-reader** subagent three things: the draft's file path; who the reader is, in a line, from `01 Planning/Book Brief.md`; and what they already know, which is the Thread, Kind and Meaning of every row in `01 Planning/Thread Map.md` that opens before this chapter. Don't give it the Blueprint, the brief or this file's step 1: it has to read cold.
3. **Compare.** Put the reader's "The point" beside your two sentences. If they differ, that's the main finding: the idea got lost, and the fix is to say it plainly where the chapter first makes it, usually by the end of the opening story. Then take "Where you got lost" one spot at a time. Each is a real gap unless the draft answers it within the same paragraph; if you leave one, say why in the Changes block.
4. **Add the clarity, and nothing else**, in the next version (never overwrite). Use the smallest fix that works:
   - a term the reader hasn't met: a plain gloss where it's first used, or a pointer back ("the four-stage model from the Introduction");
   - a missing step: add it, in the order the reader would do it;
   - "it", "this" or "they" with nothing clear behind it: name the thing;
   - an example cut off from its point: one sentence that ties it back;
   - an instruction the reader couldn't act on: say what to do, with what, and how they'll know it's done;
   - a sentence read twice: split it or reorder it.
   Keep every quote, number, name and story fact exactly as it is, and every part of the chapter pattern. Write in the author's voice, using the **author-voice** skill. Add no claims and no statistics; if a fix needs a fact you don't have, leave `[CHECK: ...]` for the author. If Decisions lists the chapter as locked, write no version: put the fixes in `01 Planning/Parking Lot.md` and report them.
5. **Check.** Run `python3 -I .claude/skills/check-chapter/ai_tells.py "$PWD" "Drafts/<new file>"` and clear what it lists. Then give the cold reader the new draft and the spots from step 2, and ask only whether each one is clear now. Fix what still isn't, and stop after that one recheck.
6. **Changes block** at the top, in the drafts' usual form: `> **Changes from vN** (loop 1, clarity, DATE; not for print)`, then the words before and after, then one line per fix: where, what was missing, what was added. Copy the cold reader's "Where you skimmed" and "Left hanging" lists under it, marked "for loops 2 and 3".

When finished, update the chapter's Blueprint block, `01 Planning/Book Status.md` and `00 Start Here.md` (Where it stands, Next in order), and add one line to `01 Planning/Session Log.md` (date | job | what was done | where it stopped | next). Next is usually `/edit-brevity` on the same chapter. Then tell the author in three lines or fewer what the cold reader missed and what you added.
