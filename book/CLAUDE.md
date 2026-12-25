# [Book title]: instructions for Claude

This folder is the working home of [Author name]'s book. Read this file before drafting, researching or editing anything here. Run `/setup-book` once to fill in every [bracketed] part.

## The book in one paragraph
[Who the book is for, the problem they have that they haven't named yet, what the book promises, the framework it's built on, the rough length and number of chapters, and the working title.]

## Start every session here
1. Read this file, then `00 Start Here.md`, `01 Planning/Decisions.md`, `01 Planning/Book Status.md` and the last five lines of `01 Planning/Session Log.md`.
2. Keep the context small. In the Book Blueprint, read only the roster or the block for the chapter in hand. In chapter notes, read only the sections the job needs. Never read a full transcript: search it. Read only the latest draft of the chapter in hand.
3. Do one unit of work only (ingest, brief, draft, revise, check). The shortcuts are in `.claude/skills/`.
4. Don't reopen anything in `Decisions.md` unless [Author name] asks.
5. Before finishing, update `00 Start Here.md` and `Book Status.md`, and add one line to the Session Log: date | job | what was done | where it stopped | next. Update the chapter's Blueprint block and note properties only when that chapter changed. For launch work, keep the launch plan and launch status current instead.

## Where things are
- `00 Start Here.md`: the one-page handoff. Where the book stands and what's next.
- `Book Map.base`: the dashboard. Every chapter, its stage, its interviews and drafts.
- `Book Blueprint.md`: the whole book on one page. The interview roster, the evidence map and one block per chapter. Read only the section the job needs, never the whole file.
- `Bonuses/`: reader bonuses (assessments, worksheets, checklists), one file each, tracked in `Bonuses/Bonus Status.md`.
- `01 Planning/`: the Book Mind Map (`Book Mind Map.canvas`, the whole book on one page, made by `/mind-map`), Book Brief, Book Status, Decisions, Session Log, Parking Lot, Chapter Template, How We Write This Book, the Quote Plan (which interview voices go in which chapter) and dictation question sets.
- `01 Planning/Book Launch Plan.md`: created by `/launch-plan`, the private working plan for publication, distribution, reader recruitment, promotion, budget, conversion and ongoing marketing. Read only during relevant launch work. Keep the seven manuscript steps unchanged and never commit private author plans to a public toolkit.
- `Cover/`: created by `/cover`. The Cover Brief for the designer, the Back Cover Copy, the shelf test pages, and the author's own shelf screenshots and designer concepts. Private to the author, like the launch plan.
- `01 Planning/Book to Business Plan.md`: created by `/book-to-business`, the private plan for how the book brings in business (Chandler Bolt's four steps): the offer, the next steps placed in the book, the launch, and the year after. Read only during that work.
- `Research/Comparable Books.md` and `Research/Problem Validation.md`: the books already on the shelf, and whether the book's problem is worth a book.
- `02 Interviews/`: the Interview Guide, one `Prep - Name.md` before each interview, and one note per interview with its coded findings.
- `Chapters/`: one note per chapter in the shape of `01 Planning/Chapter Template.md`. Drafts never go here.
- `Drafts/`: `Ch01 v1.md`, `Ch01 v2.md`. Never overwrite an earlier version.
- `Research/`: raw material, never edited. `Transcripts/` for interviews, `Author/` for the author's own dictation and samples, `Sources/` for articles, reports and books, `Online/` for Reddit, X and LinkedIn runs, `Studies/` for published statistics and studies. `Quote Bank.md` holds the best lines.
- `01 Planning/Parking Lot.md`: every idea that doesn't fit the current chapter, with where it belongs. Nothing the author says is dropped.
- `Workshops/`: if the book is taught live, each workshop's outline, deck and workbook, one version per file. `01 Planning/Workshop to Book Map.md` records how each workshop changes the book's structure.

## Writing rules
- The author's voice: use the `author-voice` skill (built by `/voice-capture`). If it doesn't exist yet, say so before drafting.
- [Words and habits the author never uses. For example: no em dashes, no exclamation points, no hype words such as unlock, transform, elevate, game-changer.]
- No AI tells. Before saving any draft, check it against `.claude/skills/check-chapter/ai-tells.md` and run `python3 -I .claude/skills/check-chapter/ai_tells.py "$PWD" "Drafts/<file>"`. The author-voice skill and exact quotes win over the list. To rewrite a flagged passage, use the `humanizer` skill (`/humanizer`); the author-voice skill still wins over it, and it never changes the words inside a quote.
- Every chapter follows the chapter pattern in `01 Planning/How We Write This Book.md`.
- Durability test: would the chapter's main claim have been true five years ago and still be true five years from now? If not, it belongs in an online companion, not the printed book. No screenshots, menu paths or prices in print.
- Date every statistic.
- Other books: credit what each does well, then name the opportunity for our reader. Never criticize another book.
- [No pitch for the author's services inside chapters, or the author's own rule here.]

## Evidence rules
- Quotes are exact words only. If you can't match the words to a source, don't use them as a quote.
- Interview quotes carry the transcript timestamp, like `[07:23]`, and must match the transcript in `Research/Transcripts/` word for word.
- Name an interviewee in the manuscript only when their consent is recorded as yes. Until then, describe them by role.
- Anonymize Reddit, X, LinkedIn and community quotes in the manuscript unless the person gave permission. Handles stay in `Research/`.
- Never invent interviews, numbers or client stories. If a chapter needs a story that doesn't exist yet, write `[STORY NEEDED: ...]` and add it to the chapter's `## Still needed` list.
- After any job that adds or changes quotes, run the quote checker: `python3 -I .claude/skills/check-chapter/check_quotes.py "$PWD"`. It prints `[]` when every quote matches. Fix anything it lists before finishing.

## Research tools
- All online research runs on Exa: `web_search_exa` finds pages and `web_fetch_exa` opens them. `.mcp.json` in this folder connects it, and the author approves it once. If Claude already has Exa from somewhere else, use that one.
- Search by describing the page you want in a sentence. Exa matches meaning, so a string of keywords finds less.
- A search result is a lead. Open the page with `web_fetch_exa` before you quote it or use a number from it.
- If Exa isn't connected, stop and tell the author to approve it (see "Exa" in the toolkit's getting-started guide). Use another search tool only when the author says so, or for a page Exa can't open.
- Every run note says which tool found each source.
- Exa is an outside service. Never put a client's or an interviewee's name, or anything from a transcript, in a search.

## Theme codes
The problems the reader has, coded so every quote and story can be sorted. `/setup-book` writes these with the author.
A [theme]; B [theme]; C [theme]; D [theme]; E [theme]; F [theme]; G [theme]; H [theme]; I [theme]; J other.

## Working with Claude
- Never use subagents to draft chapter prose. Use them for coding research and checking drafts.
- Ask before deleting or moving anything.
- When the title is settled (a title row goes into `Decisions.md`), tell [Author name] to buy the domain for it that day, before the title is said in public, and keep it first in Next in order in `00 Start Here.md` until they confirm. The website can come later.
