---
name: edit-brevity
description: Editing loop 2 of 3. Makes a clear chapter as short as it can be while it stays clear, then checks nothing got lost
argument-hint: [chapter number]
disable-model-invocation: true
---

Before anything else, read `00 Start Here.md`, `01 Planning/Decisions.md`, `01 Planning/Book Status.md` and the last five lines of `01 Planning/Session Log.md`. Follow every rule in CLAUDE.md. Do this one job only.

Job: loop 2 of the three editing loops on the latest draft of Chapter **$ARGUMENTS**. Loop 1 made it clear. This loop makes it brief without losing that. If the latest version has no loop 1 Changes block, run `/edit-clarity` first: cutting before the gaps are found cuts the wrong things.

1. **Scan.** Run `python3 -I .claude/skills/edit-brevity/brevity.py "$PWD" "Drafts/<latest>"`. It gives the word count, sentences over 35 words, paragraphs over 150, and four-word phrases used three or more times. These are places to look, not orders.
2. **What stays.** Read the latest Changes block. Everything loop 1 added stays. So does every quote (never cut inside one; dropping a whole quote is the author's call, so list it as a suggestion), every number, name and story beat, each part of the chapter pattern, and any phrase `01 Planning/Thread Map.md` uses to mark a thread. Its "Where you skimmed" list is where to cut first.
3. **Cut**, roughly in this order:
   - the same point made twice: keep the stronger one, usually the one with the example;
   - two examples where one does the work;
   - a section ending that restates the section;
   - an opener that announces instead of says, when nothing after it needs the setup;
   - stacked hedges and fillers ("really", "very", "just", "actually", "in many cases") where one already carries it;
   - a long sentence holding two ideas: split it, or cut the weaker idea.
   Keep the author's rhythm as the **author-voice** skill describes it. Brief isn't choppy. Never turn prose into a run of fragments or a list. Most chapters lose 5 to 15 percent; past 20, check that you haven't cut the clarity back out.
4. **Save** the next version (never overwrite). If Decisions lists the chapter as locked, write no version: put the suggested cuts in `01 Planning/Parking Lot.md` and report them.
5. **Check.** Run `python3 -I .claude/skills/check-chapter/ai_tells.py "$PWD" "Drafts/<new file>"` and clear what it lists. Then hand the new draft to the **cold-reader** subagent with the same reader line and "already known" list as loop 1. If it gets lost somewhere it didn't before, a cut went too far: put back the fewest words that fix it. One recheck only.
6. **Changes block** at the top: `> **Changes from vN** (loop 2, brevity, DATE; not for print)`, the words before and after, then the cuts grouped by kind, each with where.

When finished, update the chapter's Blueprint block, `01 Planning/Book Status.md` and `00 Start Here.md`, and add one line to `01 Planning/Session Log.md`. Next is `/edit-brevity` on the next chapter, or `/edit-threads` once every chapter has had both loops. Then tell the author in three lines or fewer how many words came out and anything that stayed long on purpose.
