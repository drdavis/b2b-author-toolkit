---
name: edit-brevity
description: Editing loop 2 of 3 for the fable. Makes a clear chapter as short as it can be while it stays clear and keeps its tone, then checks nothing got lost
argument-hint: [chapter number]
disable-model-invocation: true
---

Before anything else, follow "Start every session here" in CLAUDE.md for this chapter. Follow every rule there. Do this one job only.

Job: loop 2 of the three editing loops on the latest draft of Fable Chapter **$ARGUMENTS**. Loop 1 made it clear. This loop makes it brief without losing that. If the latest draft's opening note has no loop 1, run `/edit-clarity` first.

1. **Scan.** Run `python3 -I "[Book folder]/.claude/skills/edit-brevity/brevity.py" "$PWD" "Drafts/<latest>"`. It gives the word count, sentences over 35 words, paragraphs over 150, and four-word phrases used three or more times. These are places to look, not orders.
2. **What stays.** Everything loop 1 added. Every planted detail: before you cut an object, a name, a line of dialogue or a small joke, check `Threads/`, because if a note says it's planted here, it stays. Refrains kept on purpose, used as often as their note's Rule allows. The jokes, the running prop, the Workbook Page's four parts. The opening note's "Where you skimmed" list is where to cut first.
3. **Cut**, roughly in this order:
   - the same beat twice: a worry, a realization or a joke landing a second time;
   - the lesson explained twice: when a character says it, the narrator doesn't say it again;
   - stage business that doesn't move the scene or show who someone is;
   - dialogue tags where the speaker is already clear, and adverbs on the ones that stay;
   - description past what the scene needs;
   - the mentor teaching a step the reader already has.
   Brief isn't choppy, and the tone stays the one the Brief sets. Don't go under the lengths the Brief sets for the chapter and the Workbook Page.
4. **Save** the next version, `Drafts/Fable ChNN vN.md` (never overwrite), opening with the usual short note: the date, "Loop 2, brevity", the words before and after, and the cuts grouped by kind.
5. **Check.** Run the AI-tells scan from the book folder on the new file, with `--dialogue`, and `python3 -I .claude/skills/check-threads/check_threads.py "$PWD" N`. Then hand the new draft to the **cold-reader** subagent with the same inputs as loop 1. If it gets lost somewhere it didn't before, a cut went too far: put back the fewest words that fix it. One recheck only.

When finished, do "After drafting" in CLAUDE.md. Then tell the author in three lines or fewer how many words came out and anything that stayed long on purpose.
