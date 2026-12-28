---
name: copy-edit
description: The final copy edit, after the drafts are checked. Makes every page clear on one read at the reader's level, clears up hard-to-follow quotes, and keeps a change log and a style sheet
argument-hint: "[chapter number | all]"
disable-model-invocation: true
---

Before anything else, read `00 Start Here.md`, `01 Planning/Decisions.md`, `01 Planning/Book Status.md` and the last five lines of `01 Planning/Session Log.md`. Follow every rule in CLAUDE.md. Do this one job only.

Job: the final copy edit of **$ARGUMENTS** (a chapter number, or `all` once the trial below is approved). If nothing was given, take the next chapter with no copy-edited version.

This comes last. The chapter has been revised, any editing loops this folder has (`/edit-clarity`, `/edit-brevity`, `/edit-threads`) are done, and `/check-chapter` found nothing serious. If not, say which is missing and ask whether to go ahead.

The rules of the edit are in `copy-editor.md`, beside this file. Read it in full before you touch a sentence.

1. **Settle the rules, once per book.** Look in Decisions for a row called "Copy edit". If there isn't one, show the author up to ten quotes and sentences from the drafts that stop a first-time reader, then ask the six questions near the end of `copy-editor.md`, each with your recommended answer. Wait. Write the answers into Decisions as one "Copy edit" row.
2. **Try it on one chapter first.** The first chapter you edit is a trial. Pick a middle chapter with several quotes, do steps 3 to 8 on it, show the author ten or so before-and-after pairs, and stop. Edit the rest only after the author says yes. Write that yes into the "Copy edit" row.
3. **Measure.** Run `python3 -I .claude/skills/copy-edit/grade.py --list 10 "Drafts/<latest draft>.md"`. Note the reading grade, the word count and the hardest paragraphs.
4. **Edit,** pass by pass, as `copy-editor.md` lays out. Make every edit yourself; no subagent rewrites prose. Use the **author-voice** skill. Before you reword or trim a comment, find it in `Research/` and read the lines around it.
5. **Save** as the next version; never overwrite. At the top, a Changes block for this edit: the grade and the words before and after, then the changes a reader would notice.
6. **Check** the new version: the grade again; `python3 -I .claude/skills/check-chapter/ai_tells.py "$PWD" "Drafts/<new file>"`; every word inside quotation marks against its source in `Research/`; and every copy of a changed line elsewhere in the book (prompts collected at the back, worksheets, figure captions, cross-references by heading).
7. **Two fresh readers.** Give the new version to an agent that hasn't seen the old one or your notes (the **cold-reader** agent, if this folder has it) and ask where it had to stop or read twice. Give a second agent the old and new versions side by side and ask only for changes in meaning: a fact, number, name, step or limit lost, added, or made stronger or weaker. Fix what they find, once.
8. **Log it.** Add to `01 Planning/Copy Edit Log.md`: where, the words before, the words after, why. A reworded comment also gets its source, so it can go back. Add every spelling, capital, number and naming choice to `01 Planning/Style Sheet.md`. Put anything only the author can answer in a short "For the author" list at the top of the log, each with your suggested words.

After the last chapter, do the front matter, the back matter and the captions the same way. Then lay the book out and proofread the pages: headings, captions, page breaks, and any drawing whose words no longer match the text. Compare the words on the finished pages with the words in the drafts, too (`pdftotext` on the print PDF is enough). A layout can drop a line at a page break without any warning.

**When you report,** say what the changed text sets off: the print file and its page count (the count sets the cover's spine), the ebook, the audiobook lines already recorded, and any page online that copies the text. Change nothing that is already published without the author's yes for that item.

When finished, update `01 Planning/Book Status.md` and `00 Start Here.md`, and add one line to `01 Planning/Session Log.md` (date | job | what was done | where it stopped | next). Then tell the author in three lines or fewer the grade before and after, the biggest changes, and what needs their answer.
