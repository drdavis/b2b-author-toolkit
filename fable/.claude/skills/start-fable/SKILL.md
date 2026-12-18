---
name: start-fable
description: Set up a business fable from a nonfiction manuscript. Read the manuscript's outline and ideas, interview the author for the protagonist, mentor and running prop, then fill in the Brief, Chapter Map and Concepts and plant the first threads
argument-hint: "[path to the book folder]"
disable-model-invocation: true
---

Job: set this folder up for a fable that teaches the same method as the author's nonfiction book. Run once.

1. **Find the manuscript.** The book folder is `$ARGUMENTS` if given; otherwise ask where it is (usually next to this folder in the same vault, like `../My Book`). Check that it has `CLAUDE.md` and `Drafts/`, and change nothing in it. Read its `CLAUDE.md`, `01 Planning/Book Brief.md` and `01 Planning/Book Status.md`. If the book wasn't built with this toolkit, ask for the manuscript file instead and read it the same way, one chapter at a time; then tell the author to copy `book/.claude/skills/check-chapter/` from the toolkit into this folder's `.claude/skills/`, and point the AI-tells command in `CLAUDE.md` at that copy.
2. **Read the method, one chapter at a time.** For each chapter, open its latest draft in `Drafts/` and note: its one job, the idea it teaches in the manuscript's own words, any phrase it credits to someone, and every real person it names. Keep the notes short and move to the next chapter; don't hold whole drafts in mind. Also collect the names in the Book Blueprint's Interview roster and in `02 Interviews/`.
3. **Show the author what you found**, on one screen: the method and its parts in the manuscript's words, the chapter list with each chapter's job, the terms that must stay word for word, the credits, and the real names. Ask what's wrong or missing.
4. **Interview the author, one question at a time.** Wait for each answer before asking the next. Skip anything the manuscript already answers and confirm it in the summary instead. Cover, in this order:
   - the story in one sentence: who changes, from what, to what;
   - the protagonist: name, age, work, what they're good at, and the belief that keeps them stuck (usually the one the method corrects);
   - the mentor: how they know the protagonist, how they learned the method, and one place where the protagonist teaches them back;
   - the supporting cast: two to five people, for warmth and humor;
   - the running prop: one object that changes as each part of the method gets built and is complete in the last chapter. If the author has none, offer three ideas drawn from the manuscript's own images and let them pick one or turn all three down;
   - the tone, in three words, and a book it should feel like;
   - how many chapters, how long each, and whether they fall into parts;
   - the Workbook Page: keep The Lesson, Where Are You? and Your 15-Minute Move, and ask whether they want a tracking line tied to the running prop;
   - the closing: what the self-assessment covers and what the author's note points to;
   - anyone real they want in the story. Real people stay out unless the author names them here and says yes.
   Check every character's first name against the real names from step 2. If one matches, say so and suggest another.
5. **Show a one-screen summary** and ask what to change. Write nothing until the author says it's right.
6. **Write:**
   - `Fable - Brief.md` from the answers;
   - every [bracketed] part of `CLAUDE.md`, with `[Book folder]` as a path from this folder (like `../My Book`). Prove the path works: `python3 -I "<book folder>/.claude/skills/check-chapter/ai_tells.py" --selftest` should print `selftest ok`;
   - `Fable - Chapter Map.md`: one row per chapter, each tied to the manuscript chapter it teaches from, with the running prop's change. If the fable changes the manuscript's order or leaves part out, say why under the table;
   - `Fable - Concepts.md`: one row per idea the story must teach, with the manuscript's exact words. Search the draft for each phrase before writing it, and use only words that are there exactly;
   - `Fable - Story Bible.md`: the characters as agreed, marked *planned* until a draft puts them on the page, and the real names under "Names already used by real people";
   - the first threads in `Threads/`, each from `Fable - Thread Template.md` with `planted` and `due` taken from the Chapter Map: one for the running prop, one for the protagonist's stuck belief, and one for anything else already planned that has to pay off later;
   - `Fable - Start Here.md`: one row per chapter and the closing, the author's calls so far with today's date, and Next.
7. Run `python3 -I .claude/skills/check-threads/check_threads.py "$PWD" 1` and show what Chapter 1 has to carry.

When finished, tell the author in three lines or fewer what you did and what comes next. Recommend `/draft-fable` next.
