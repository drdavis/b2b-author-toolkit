---
name: edit-clarity
description: Editing loop 1 of 3 for the fable. A cold read finds where a chapter's story or lesson gets lost; a new version adds the clarity it needs
argument-hint: [chapter number]
disable-model-invocation: true
---

Before anything else, follow "Start every session here" in CLAUDE.md for this chapter. Follow every rule there. Do this one job only.

Job: loop 1 of the three editing loops (clarity, then brevity, then threads) on the latest draft of Fable Chapter **$ARGUMENTS**. Can a reader follow the story easily, and does the lesson land, or did something get lost between the plan and the page? This loop adds clarity. Cutting is loop 2.

1. **The plan.** Read the chapter's row in `Fable - Chapter Map.md` and the ideas it teaches in `Fable - Concepts.md`. Write down for yourself, one sentence each: what happens, what the protagonist learns, and what the reader does on the Workbook Page.
2. **The cold read.** Hand the **cold-reader** subagent three things: the draft's file path; who the reader is (the reader `Fable - Brief.md` describes, reading a short business fable; most haven't read the nonfiction book); and what they know of the story so far, which is, for each thread the thread check lists as due, its "What it means" line and its "What the reader knows so far" lines for earlier chapters. Nothing else: it has to read cold.
3. **Compare.** If the reader's story or lesson differs from your sentences, that's the main finding. Then take "Where you got lost" one spot at a time. Each is a real gap unless the draft answers it within a few lines; if you leave one, say why in the opening note.
4. **Add the clarity, and nothing else**, in the next version, `Drafts/Fable ChNN vN.md` (never overwrite). Use the smallest fix that works:
   - lost in the scene: a line at the top saying where, when, and who's in the room;
   - lost in dialogue: a speaker tag, or an action beat that shows who's talking;
   - a choice that seems to come from nowhere: a beat that shows what the character wants or fears;
   - a jump: the missing step, in a line;
   - a callback the reader doesn't remember: a few words that bring it back;
   - the lesson lost: one character says it plainly, once, in their own voice, never as a narrator's moral;
   - a Workbook Page step the reader couldn't do: say what to do, with what, in the time the page gives.
   Use the method's words exactly as `Fable - Concepts.md` gives them. Keep the Brief's tone. Keep every planted detail (check `Threads/` before you touch one). Stay inside the chapter and Workbook Page lengths the Brief sets.
5. **Check.** Run the AI-tells scan from the book folder on the new file: `python3 -I "[Book folder]/.claude/skills/check-chapter/ai_tells.py" "$PWD" "Drafts/<new file>" --dialogue`, and clear what it lists. Run `python3 -I .claude/skills/check-threads/check_threads.py "$PWD" N`. Then give the cold reader the new draft and the spots from step 2, and ask only whether each one is clear now. Fix what still isn't, and stop after that one recheck.
6. **The opening note.** Start the draft with the usual short blockquote: the date, "Loop 1, clarity", and one line per fix. Under it, copy the cold reader's "Where you skimmed" and "Left hanging" lists, marked "for loops 2 and 3", then "(Not for print.)".

When finished, do "After drafting" in CLAUDE.md (thread notes, Start Here). Then tell the author in three lines or fewer what the cold reader missed and what you added.
