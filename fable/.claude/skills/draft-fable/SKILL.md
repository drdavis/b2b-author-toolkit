---
name: draft-fable
description: Draft the next fable chapter, or the next two once Chapter 1 is approved, each with its Workbook Page, then update the threads, Story Bible and Start Here
argument-hint: "[chapter number]"
disable-model-invocation: true
---

Before anything else, read `CLAUDE.md` and do what its "Start every session here" says. Follow every rule in it. Do this one job only.

Job: draft the next chapter or chapters. Start at chapter **$ARGUMENTS** if given; otherwise at the first chapter in `Fable - Start Here.md` with no draft.

1. **How many.** If Chapter 1 isn't agreed yet, draft Chapter 1 alone. Before it, give the story and the method back in a short paragraph each, and ask up to three questions about anything unclear in the manuscript or the Brief. Otherwise, check that the chapter before is agreed (ask if it isn't marked), then draft two chapters. If the author has given notes on a chapter instead, save its next version with the notes applied, follow steps 4 and 5 for it, and draft nothing new.
2. **Read for each chapter.** Run `python3 -I .claude/skills/check-threads/check_threads.py "$PWD" N` and read the thread notes it lists. Read the chapter's row in the Chapter Map, its rows in Concepts, the latest draft of the chapter before, and the manuscript chapter the map names (only that chapter).
3. **Write** the chapter, then its Workbook Page under `## Workbook Page N: Title`, at the length and in the tone the Brief gives. When the story names an idea, use the words in Concepts. Where a real-world number would help, write `[STAT: what's needed]`.
4. **Save** to `Drafts/Fable ChNN vN.md` (the next version; never overwrite) with properties `chapter`, `version`, `status: with the author`, `words`, `threads` (links) and `tags: [fable, draft]`. Open it with a blockquote: the date, what changed from the last version, and "(Not for print.)".
5. **Do the "After drafting" steps** in `CLAUDE.md`: thread notes, new threads, the Story Bible, the thread check, the AI-tells scan with `--dialogue`, and Start Here.
6. **Stop.** Tell the author in three lines or fewer what you drafted, anything the thread check or the scan flagged that you kept on purpose, and what you need from them.
