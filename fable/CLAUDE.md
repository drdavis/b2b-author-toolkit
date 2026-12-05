# [Fable title]: instructions for Claude

This folder holds the fable edition of [Author name]'s book *[Nonfiction title]*: a short business fable that teaches the book's method through a story. The nonfiction book lives in `[Book folder]`. Run `/start-fable` once to fill in every [bracketed] part.

## The fable in one paragraph
[The story in one sentence, who it's for, the protagonist and the mentor, the running prop, how many chapters and how long, and what the reader should do after the last page.]

## Start every session here
1. Read this file, then `Fable - Start Here.md`, `Fable - Brief.md`, `Fable - Chapter Map.md`, `Fable - Concepts.md` and `Fable - Story Bible.md`.
2. Run the thread check for the chapter in hand: `python3 -I .claude/skills/check-threads/check_threads.py "$PWD" N`. It lists the threads due. Read those notes in `Threads/`, and only those.
3. Read the latest draft of the chapter before. For the method, read the manuscript chapter the Chapter Map names, in its latest draft in `[Book folder]/Drafts/`. Read only that chapter.
4. Do one job only: set up, draft, revise or check. The shortcuts are in `.claude/skills/`.

## Rules
- **The manuscript is the source of truth for the method.** Don't invent steps, tools, frameworks, statistics or studies. When the story names an idea, use the manuscript's exact words for it, as listed in `Fable - Concepts.md`. Numbers inside the story (a character's age, a client's late orders) are fiction and fine. A number about the real world needs a source in the manuscript, or a `[STAT: what's needed]` placeholder for the author.
- **No real people as characters.** Never use a real person, client or interviewee as a character, even renamed or blended with someone else, unless the author names that person in `Fable - Start Here.md` under the author's calls and says yes. Check every new character's name against "Names already used by real people" in the Story Bible.
- **Read only in the book folder.** Never change anything in `[Book folder]`.
- **Names.** Every file here starts with `Fable` or `Thread - `. The book folder in the same vault uses `Ch01 v1.md` and `00 Start Here.md`, and Obsidian links would cross.
- **Drafts.** Save to `Drafts/Fable ChNN vN.md`: `Fable Ch05 v1.md`, then `Fable Ch05 v2.md`. Never overwrite a version. Each draft opens with a short blockquote: the date, what changed from the last version, and "(Not for print.)". Its properties carry `chapter`, `version`, `status` (`with the author` or `agreed`), `words` and `threads`.
- **Pace.** Draft Chapter 1 alone and wait for the author's approval. After that, two chapters per reply, then stop and wait.
- **The Workbook Page.** After every chapter, under its own heading, `## Workbook Page N: Title`, in the shape the Brief gives. Never put it in a blockquote: the AI-tells scan skips blockquotes.
- **Durability.** Don't name a year, a price or a platform feature that will date.
- **Words.** Read `[Book folder]/.claude/skills/author-voice/SKILL.md` once a session for the words and habits the author never uses. The story's tone comes from the Brief. [Words and habits the author never uses. For example: no em dashes, no exclamation points, no hype words such as unlock, transform, elevate, game-changer.]

## After drafting
1. Put every thread the chapter touches in its `threads:` property, as links (`"[[Thread - Name]]"`). The thread check and Obsidian's backlinks both read it.
2. Add one line to each of those thread notes under "What the reader knows so far". Set `status: paid off` when a thread is finished.
3. Anything planted that should come back later gets its own note in `Threads/`, made from `Fable - Thread Template.md`, with `planted:` and `due:`. New people, places, dates and numbers go in the Story Bible.
4. Run the thread check again. Fix what it lists, or say in the thread note why the plan moved and change its `due:`.
5. Run the AI-tells scan, dialogue included: `python3 -I "[Book folder]/.claude/skills/check-chapter/ai_tells.py" "$PWD" "Drafts/<file>" --dialogue`. Clear every "to fix" line, or keep it on purpose and say why in the draft's note. To rewrite a flagged passage, follow `[Book folder]/.claude/skills/humanizer/SKILL.md`. The author's voice wins over both.
6. Update `Fable - Start Here.md`: the status table, Next, and anything waiting on the author.

## Where things are
- `Fable - Start Here.md`: where the fable stands, what's next, the author's calls and what's waiting on them.
- `Fable - Brief.md`: the story, the characters, the running prop, the tone, the length and the Workbook Page.
- `Fable - Chapter Map.md`: what each chapter teaches, the manuscript chapter it draws from, and the running prop.
- `Fable - Concepts.md`: each idea the story teaches, in the manuscript's exact words.
- `Fable - Story Bible.md`: the facts of the story, and the names of real people that no character may use.
- `Fable - Thread Template.md`: the shape of a thread note.
- `Threads/`: one note per story thread, `Thread - Name.md`.
- `Drafts/`: every version of every chapter and the closing.

## Working with Claude
- Never use subagents to draft fable prose. Use them for checking drafts.
- Ask before deleting or moving anything.

## Editing loops
Once every chapter is drafted and approved, three loops, in order: `/edit-clarity N` (a cold reader finds where the story or lesson gets lost; the new version adds clarity), `/edit-brevity N` (as short as it can be while it stays clear), and, when every chapter has had both, `/edit-threads` across the fable (every thread planted pays off, and a thread that returns chapters later reminds the reader). A fourth, `/edit-workbook N` (or `closing`), runs on each chapter after loops 1 and 2: a first-time reader tries to fill in the Workbook Page with a pen, and the new version answers every "what goes here?". The cold reader and the first-timer are in `.claude/agents/`.
