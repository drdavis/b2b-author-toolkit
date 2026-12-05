# The fable edition

Once your nonfiction book is written, or close, the same planning can carry a second book: a short business fable that teaches your method through a story, in the tradition of *The Goal* and *Who Moved My Cheese?*. Some readers who would never open a how-to book will read a story, and a fable gives you something easy to hand to a client, a team or a workshop room.

Most of the hard work is already done. Your book settled the method, gave each chapter one job, and put an exact name on every idea. The fable folder borrows all of that, so the story sessions can think about the story, and nobody invents a new method halfway through Chapter 7.

## What you need

- Your book folder from this toolkit, with a draft of every chapter the fable will teach.
- About an hour for setup, then a session for every two chapters.

## Set it up

1. Copy the `fable` folder into your vault, next to your book folder, and rename it, like `My Book - Fable`. It has its own hidden `.claude` folder with the fable shortcuts.
2. Open it in Claude's Code tab and type `/start-fable ../My Book`, with the path to your book folder.
3. Claude reads the manuscript one chapter at a time, shows you the method and the real names it found, then interviews you for the protagonist, the mentor and the running prop. When you say the summary is right, it fills in the Brief, the Chapter Map and the Concepts, and plants the first threads.

## The pieces

- **Brief**: the story in one sentence, the characters, the running prop, the tone, the length, and the shape of the Workbook Page.
- **Chapter Map**: one row per chapter. What it teaches, the manuscript chapter it draws from, and what happens to the running prop.
- **Concepts**: each idea the story must teach, in the manuscript's exact words, and the scene that shows it. This is what keeps the fable from drifting away from the book.
- **Story Bible**: the facts of the story, so Chapter 9 doesn't contradict Chapter 3. People, places, numbers, a timeline, and the names of real people in your book, so no character borrows one.
- **Threads**: one note for each thing the story plants and has to bring back, whether an object, a line of dialogue, a promise or a person. Each note says the chapter it was planted in and the chapters it's due in.
- **Drafts**: `Fable Ch05 v1.md`, `Fable Ch05 v2.md`, never overwritten. Each opens with a note saying what changed, marked "(Not for print.)".
- **Workbook Page**: after every chapter. The Lesson in one sentence, Where Are You? in three questions, Your 15-Minute Move, and an optional checkbox line that ties the move to the running prop. The closing adds a one-page self-assessment and a short note from you.

## Writing it

```mermaid
flowchart LR
  S["/start-fable"] --> D1["/draft-fable<br/>Chapter 1"] --> A["you approve"] --> D2["/draft-fable<br/>two chapters"] --> C["/check-threads"]
  C -. next two .-> D2
```

`/draft-fable` drafts Chapter 1 and stops. Once you approve it, each run drafts the next two chapters, each with its Workbook Page, and stops again. To change a chapter, give Claude your notes and it saves the next version.

After every draft, Claude updates the thread notes, the Story Bible and Start Here, then runs two checks:

- **The thread check.** A story plants a lot of small things, and over twelve chapters some get dropped. `/check-threads 6` lists the threads due in Chapter 6 and any the latest draft left out. It reads only the `planted:` and `due:` properties in the thread notes and the `threads:` property in each draft, so it runs in a second. Run it yourself any time:

  ```
  python3 -I .claude/skills/check-threads/check_threads.py "$PWD" 6
  ```

- **The AI-tells scan.** The same scan the book uses, run from the book folder with `--dialogue`, because in a fable most of the words sit inside quotation marks and the scan skips quotes unless it's told otherwise.

### The editing loops

Once every chapter is drafted and approved, the fable gets the book's three loops, tuned for a story: `/edit-clarity N` (where am I, who's talking, why did she do that, did the lesson land), `/edit-brevity N` (the same beat twice, a lesson explained twice, but never a planted detail or the jokes) and `/edit-threads`, which reads the thread notes and the drafts' `threads:` properties to flag a thread that comes back after two or more chapters away, so the chapter can give the reader a reminder beat, and threads whose payoff chapter is drafted but still marked open. A fourth, `/edit-workbook N`, has a first-time reader try to fill in each chapter's Workbook Page. Its first job is a rule the fable needs once: where readers write their answers (a notebook kept for the book, lines on the page). The author decides it, it goes in CLAUDE.md, and every page follows it.

## The rules it keeps

- The manuscript is the source of truth. The fable teaches nothing the book doesn't, and real-world numbers need a source in the book or a `[STAT: ...]` placeholder.
- No real people as characters, even renamed, unless you name the person and say yes.
- The book folder is read only. Nothing in it changes.
- Every file starts with `Fable` or `Thread - `, so Obsidian links never cross into the book folder.
- Drafts are never overwritten.
- No year, price or platform feature that will date the story.

## Making it yours

Everything is plain text. The chapter length, the tone and the Workbook Page live in `Fable - Brief.md`; the rules live in the fable folder's `CLAUDE.md`; the shortcuts are in `.claude/skills/`, one folder each. Ask Claude to change any of them in plain words.
