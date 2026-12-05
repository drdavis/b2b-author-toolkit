---
name: edit-workbook
description: Editing loop 4. A first-time reader tries to fill in every workbook page and exercise; the new version answers each "what goes here?"
argument-hint: [chapter number, or a file path]
disable-model-invocation: true
---

Before anything else, read `00 Start Here.md`, `01 Planning/Decisions.md`, `01 Planning/Book Status.md` and the last five lines of `01 Planning/Session Log.md`. Follow every rule in CLAUDE.md. Do this one job only.

Job: loop 4, the workbook loop, on the latest draft of Chapter **$ARGUMENTS**, or on the file named (a workshop workbook, a worksheet or a bonus page). The question: could a reader with a pen fill in every field on the page without asking anyone? If you have to ask "what goes there?", a reader will too. On a chapter, run it after loops 1 and 2, so brevity can't cut what this adds; `/edit-threads` still runs last, across the book.

1. **Find the fields.** Run `python3 -I .claude/skills/edit-workbook/workbook_scan.py "$PWD" "<file>"`. Add `--all` for a file that is all workbook, such as a workshop workbook. It lists each workbook part (This week, worksheets, fill-in pages, self-checks), every field in it, and hints: a blank with no label, a column with no heading, questions with nowhere to write, no example, no time, nothing on where the answers go next. These are places to look, not orders: the scan can't see a field that's unclear in words. The scan reads Markdown only; for an HTML print source, skip it and let the first-timer find the fields.
2. **The fill-in test.** Hand the **first-timer** subagent:
   - the file path and the parts to work (the scan's headings);
   - who the reader is, with a made-up practice to answer for. Make one up that fits the reader in `01 Planning/Book Brief.md`, and change it for a page aimed at someone else;
   - what they already know: the Thread, Kind and Meaning of every row in `01 Planning/Thread Map.md` that opens before this chapter (for a workshop workbook, the rows that open before the chapters it teaches).
   Don't give it the brief or this file: it has to come to the page cold.
3. **Read the report field by field.** A field is a real gap if the reader's "what goes there" differs from what the page means, if it wrote "can't tell", or if anything stopped it. Leave one only if the page already answers it, and say why in the Changes block. Its "Before I'd start, I'd ask" list is the page's missing instructions.
4. **Fix, with the fewest words that work**, in the next version (never overwrite):
   - a field with no label, or an unclear one: a label that says what goes there;
   - no room to write: add room (lines, a box, a table row), or say where to write it;
   - no amount: say how many or how long ("three", "one sentence");
   - an input from somewhere else: name where it comes from ("your assessment results", "the list from Chapter 3");
   - no example: one short filled-in example beside the field. Use a person the chapter already has. Otherwise a generic one marked "for example", with no names, no results and no numbers presented as real;
   - a checkbox: say what checking it means;
   - an answer with no next use: one line on where it goes next ("You'll bring this to Chapter 12");
   - a time missing or unbelievable: use the one Decisions or the brief gives; if there's none, leave `[CHECK: time it]`.
   Keep the chapter pattern and every quote, number and name. Write in the author's voice, using the **author-voice** skill. Add no claims and no statistics; if a fix needs a fact you don't have, leave `[CHECK: ...]` for the author. If Decisions lists the chapter as locked, write no version: put the fixes in `01 Planning/Parking Lot.md` and report them. A page with a copy elsewhere (a printable worksheet, a bonus, a workshop workbook) must match it: fix the copy in the same job if it's in this folder, and list any that isn't.
5. **Check.** Run `python3 -I .claude/skills/check-chapter/ai_tells.py "$PWD" "<new file>"` and clear what it lists, then the scan again. Then give the first-timer the new version and its earlier fields, and ask only whether each one can be filled in now. Fix what still can't, and stop after that one recheck.
6. **Changes block** at the top: `> **Changes from vN** (loop 4, workbook, DATE; not for print)`, the words before and after, then one line per field: where, what the reader couldn't tell, what was added. A workshop workbook or bonus file gets a new version file named the way its folder names them (for example `Workbook v4.md`), with the same block.

When finished, update the chapter's Blueprint block (or the workshop hub for a workshop file), `01 Planning/Book Status.md` and `00 Start Here.md`, and add one line to `01 Planning/Session Log.md`. Then tell the author in three lines or fewer which fields a reader couldn't fill in and what you added.
