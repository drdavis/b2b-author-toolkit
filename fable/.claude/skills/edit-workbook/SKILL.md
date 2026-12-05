---
name: edit-workbook
description: Editing loop 4 for the fable. A first-time reader tries to fill in a chapter's Workbook Page; the new version answers each "what goes here?"
argument-hint: [chapter number, or "closing"]
disable-model-invocation: true
---

Before anything else, follow "Start every session here" in CLAUDE.md for this chapter. Follow every rule there. Do this one job only.

Job: loop 4, the workbook loop, on the Workbook Page of the latest draft of Fable Chapter **$ARGUMENTS** (or, for "closing", the Closing's self-assessment and any tracking page). The question: could a reader with a pen do every part of the page (The Lesson, Where Are You?, Your 15-Minute Move and any tracking line, in the shape the Brief gives) without asking anyone? If the author has to ask "what goes there?", a reader will too. Run it after loops 1 and 2 on the chapter; `/edit-threads` still runs last.

1. **Find the fields.** Run `python3 -I "[Book folder]/.claude/skills/edit-workbook/workbook_scan.py" "$PWD" "Drafts/<latest>"`. It lists every field on the page (questions, blanks, checkboxes, table cells) and hints: questions with nowhere to write, no example, no time, nothing on where the answers go next, a column with no heading. Places to look, not orders.
2. **Where readers write.** The Workbook Pages ask questions but the fable has no rule yet for where the answers go. If CLAUDE.md doesn't give one, ask the author once (a notebook kept for the book, lines on the page, or the margin), add the answer to CLAUDE.md, and apply it on every page from then on. Never invent a different answer per page.
3. **The fill-in test.** Hand the **first-timer** subagent: the draft's file path and the parts to work (the scan's headings); who the reader is (the reader `Fable - Brief.md` describes, reading a short business fable; most haven't read the nonfiction book), with a made-up practice that fits that reader to answer for; and what they know of the story so far, the same list `/edit-clarity` gives the cold reader (for each thread the thread check lists as due, its "What it means" line and its "What the reader knows so far" lines for earlier chapters). Nothing else.
4. **Read the report field by field.** A field is a real gap if the reader's "what goes there" differs from what the page means, if it wrote "can't tell", or if anything stopped it. Leave one only if the page already answers it, and say why in the opening note.
5. **Fix, with the fewest words that work**, in the next version, `Drafts/Fable ChNN vN.md` (never overwrite):
   - a question with no room: apply the rule from step 2;
   - no amount: say how many or how long ("three", "one sentence");
   - an input from earlier: name it ("the list you made in Chapter 3", "your assessment results");
   - no example: point to what the protagonist did in this chapter, or add their version filled in under the step. If the chapter never shows them doing it, add one sentence to the scene where they do, rather than an example from nowhere;
   - the tracking line: say what checking the box means and what the reader does with the running prop, in the words `Fable - Concepts.md` uses for it. Don't change the prop's rules;
   - Your 15-Minute Move: it has to fit fifteen minutes; if it can't, say what to do in fifteen and what can wait;
   - The Lesson: one sentence, as the Brief asks.
   Use the method's words exactly as `Fable - Concepts.md` gives them. Keep the Brief's tone. Keep every planted detail (check `Threads/` first). The Workbook Page stays inside the length the Brief sets; if a fix can't fit, tell the author which part to move. The Closing's pages and every chapter's tracking line must still agree with each other.
6. **Check.** Run the AI-tells scan from the book folder: `python3 -I "[Book folder]/.claude/skills/check-chapter/ai_tells.py" "$PWD" "Drafts/<new file>" --dialogue`, and clear what it lists; run the workbook scan again and `python3 -I .claude/skills/check-threads/check_threads.py "$PWD" N`. Then give the first-timer the new version and its earlier fields, and ask only whether each one can be filled in now. Fix what still can't, and stop after that one recheck.
7. **The opening note.** Start the draft with the usual short blockquote: the date, "Loop 4, workbook", and one line per field fixed, then "(Not for print.)".

When finished, do "After drafting" in CLAUDE.md (thread notes, Start Here). Then tell the author in three lines or fewer which parts of the page a reader couldn't fill in and what you added.
