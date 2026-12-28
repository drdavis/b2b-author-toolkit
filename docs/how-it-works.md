# How it works

## The idea underneath

In April 2026, Andrej Karpathy published a short idea file called [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f): a pattern for building a personal knowledge base with an AI. Instead of asking the AI to search a pile of documents every time, you keep the raw documents untouched and let the AI write and maintain a set of linked notes on top of them. Every new source makes the notes richer, and the notes compound over time.

That's a great fit for a book. A business book is built from raw material (interviews, client stories, research, your own thinking) and the hard part is keeping all of it organized and honest across months of work. This toolkit applies Karpathy's pattern to that job, and adds the pieces a book needs: chapters, a writing pipeline, a voice, and a way to check every quote.

## Three layers of files

```mermaid
flowchart LR
  R["Research/<br/>raw material<br/>never edited"] --> N["Chapters/ and 02 Interviews/<br/>linked notes<br/>Claude maintains"]
  N --> D["Drafts/<br/>versioned drafts<br/>never overwritten"]
  C["CLAUDE.md<br/>the rules"] -.-> N
  C -.-> D
```

1. **Raw material** in `Research/`: transcripts, sources, your dictation, online posts. Claude reads these but never changes them. This is what makes the quote checker possible.
2. **Linked notes**: one note per chapter and per interview. Every shortcut writes to the same sections of the same notes, so material lands in a predictable place and the chapter grows as evidence comes in.
3. **Drafts**: written from a chapter's brief, saved as new versions, never overwritten, so you can always go back.

`CLAUDE.md` sits over all of it: the book, the reader, the rules. Claude reads it every session.

Claude Code also keeps a memory file of its own, outside this folder, where it saves things it learns about how you like to work (a correction you gave it, a preference you stated). You don't need to set it up, and it doesn't come with the download. The two work together: CLAUDE.md holds the rules of the book, memory holds what Claude has learned about working with you. To see or edit it, type `/memory` in the Code tab.

## Why a folder and not a chat

A chat holds everything in Claude's working memory at once, and a book outgrows that fast. Every transcript, draft and note you paste in takes up room, and once it fills, Claude starts losing track of things from earlier in the conversation. The folder fixes that. Claude reads only what the job in front of it needs (one chapter's block in the Blueprint, the sections of one chapter note, the latest draft) and leaves the rest on disk until it's needed. That's why the shortcuts are so specific about what to read, and why one job per session matters.

## The seven steps

```mermaid
flowchart LR
  M["1 Mind map<br/>/mind-map"] --> O["2 Outline<br/>/setup-book"] --> D["3 First draft<br/>/draft"] --> I["4 Interview<br/>/ingest-interview"] --> R["5 Research<br/>/research-stats"] --> F["6 Refine<br/>/revise"] --> C["7 Check<br/>/check-chapter"]
  F -. new material .-> I
```

Most books start as a pile of ideas. `/mind-map` gets the pile onto one page first, as an Obsidian Canvas you can see and rearrange, with anything still unsettled marked as a question. `/setup-book` turns that page into the outline: the chapter notes, the Blueprint and the status table. Each chapter then gets a first draft, by writing, dictating or teaching it live in a workshop, with gaps marked rather than invented. Workshops do a second job: each one tests that part's structure, and a structure pass afterwards (`01 Planning/Workshop to Book Map.md`) turns what worked in the room into the final outline. Interviews fill the gaps and test whether each chapter's idea holds up; research adds published numbers, each read at its source. One revision takes in both, and a final check matches every quote and number to its source. Steps 4 to 6 repeat as new material comes in, and each chapter moves through the six layers below.

## Publishing and launch run in parallel

`/launch-plan` creates a separate working plan in `01 Planning/Book Launch Plan.md`. It starts with the same reader and promise as the manuscript, then adds publication readiness, distribution, launch team, promotion, business outcomes and measurement. Preparation can begin before editing is finished; publication requires final approval. The chapter layers below do not change. [See the launch workflow](book-launch.md). `/cover` plans the cover for that workstream once the title and subtitle are final, and keeps its files in `Cover/`.

`/book-to-business` plans how the book brings in business, following Chandler Bolt's four steps: decide the offer first, place the next steps inside the book, launch, and keep using the book for a year. It writes `01 Planning/Book to Business Plan.md` and hands the launch calendar to `/launch-plan`.

## The six layers a chapter moves through

```mermaid
flowchart LR
  E[evidence] --> V[voice] --> B[brief] --> Dr[draft] --> Rv[revised] --> Ch[checked]
```

Every chapter note has a `layer` property, and the Book Map groups chapters by it, so you can see the whole book's progress at a glance. The order matters. Evidence and your own stories come first, then a one-page brief you approve, then the draft. A draft written before the evidence reads like everyone else's book.

## Properties are what make it visible

Every note starts with a small block of properties:

```yaml
---
up: "[[00 Start Here]]"
chapter: 3
layer: brief
interviews: ["[[2026-10-01 Jane Smith|Jane Smith]]"]
sources: ["[[Research/Sources/2026 Buyer Survey - note]]"]
updated: 2026-10-28
tags: [book, chapter]
---
```

The Book Map reads these to build the dashboard. ExcaliBrain reads `up` to put the book above each chapter, and the links in `interviews` and `sources` to put the evidence around it. Graph view draws a line for every link. That's why the shortcuts always write people and sources as `[[links]]` and never as plain names.

## Why the quote checker matters

Business readers forgive a lot, but not a misquote. Every interview quote carries a timestamp, like `[07:23]`, and `check_quotes.py` confirms the exact words appear in the transcript starting on that line. Research quotes have to appear in a file in `Research/`. It prints `[]` when everything matches. Run it any time:

```
python3 -I .claude/skills/check-chapter/check_quotes.py "$PWD"
```

`/check-chapter` goes further. It hands the draft to a separate checking agent that didn't write it, so the review isn't marking its own homework.

## Why facts get their own check

A quote can be exact and still say something that isn't true, and a true number can be stretched until it says more than its source does. `/fact-check` asks the other question: is this so? A small scanner, `claims.py`, lists every sentence with a figure, a date, a study or a named person or firm in it, so nothing gets skipped, and it over-lists on purpose:

```
python3 -I .claude/skills/fact-check/claims.py "Drafts/Ch03 v2.md"
```

Then a checking agent that didn't write the draft opens the source for each outside claim: the publisher's own page, report or paper, never a search result or an article that repeats the number. It compares the number, who was asked, what was measured and the date. Interview lines are checked against the transcript, your own stories are marked as yours, plan figures like minutes and weeks are added up, and the same fact has to match wherever it appears. Each claim gets one verdict, from Confirmed to Wrong, Overstated or Second-hand only, with the source's exact words and the fix.

The results go to `Research/Fact Checks/`, and the running list of printed facts and their sources is `01 Planning/Fact Ledger.md`. Then it settles what it can with public sources: it keeps the line, changes it as little as possible in a new version, says plainly that it's your observation, or cuts it, and checks the changed lines again. Only what you alone could know comes back to you. It works on workshop slides, workbooks, posts and sign-up pages too, because those go out first.

## One job per session

Each session does one thing (ingest one interview, brief one chapter, draft one chapter) and ends with `/wrap`. That keeps Claude's working memory clean and keeps the Session Log honest, and the Session Log becomes a record of how the whole book got built.

## The final copy edit

`/copy-edit N` comes last, when a chapter is written, checked and ready to lay out. It has one test: would your reader get this sentence on one read, at the end of a long day? It works in passes. First it reads the chapter without touching it. Then it fixes the meaning, the comments people gave you, the reading level and the small things that have to match, and it reads the result aloud.

People talk in half sentences, and an exact quote can make a smart person hard to follow. So a clear, strong quote stays exact. A muddled one goes into plain words with the quotation marks off and the credit kept. Quotation marks always mean the person said exactly that.

It asks you six questions once, tries the rules on a single chapter, and waits for your yes before it does the rest. Two fresh readers check each new version: one says where they had to read twice, and the other compares it with the old one to be sure no fact moved. Every change goes in `01 Planning/Copy Edit Log.md`, with the old words beside the new ones, so anything can go back. `01 Planning/Style Sheet.md` keeps the spellings and numbers the same from the first page to the last.

The rules themselves are in `.claude/skills/copy-edit/copy-editor.md`. You can paste that file into any AI with a chapter under it.

## Making it yours

Everything is plain text, so change anything:

- **The chapter pattern and quality gate** live in `01 Planning/How We Write This Book.md`.
- **The chapter note shape** lives in `01 Planning/Chapter Template.md`.
- **The interview questions** live in `02 Interviews/Interview Guide.md`.
- **The shortcuts** are in `.claude/skills/`, one folder each with a `SKILL.md` you can read and edit. Ask Claude to change one for you; describe what you want in plain words.
