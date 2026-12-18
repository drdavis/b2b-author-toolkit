---
name: cover
description: Plan the book's cover before a designer starts: a cover brief, the back-cover copy, a shelf test at thumbnail size, the spine estimate and the printer and store specs, then a review of the designer's concepts
argument-hint: "[brief | sheet | specs PAGES | review]"
disable-model-invocation: true
---

Before anything else, read `CLAUDE.md`, `00 Start Here.md`, `01 Planning/Book Brief.md`, `01 Planning/Decisions.md`, `01 Planning/Book Status.md` and the last five lines of `01 Planning/Session Log.md`. Read these too when they exist: `Interior/Front Matter.md` (title, subtitle, cover author line, ISBNs), `Interior/Interior Style.md` (trim), `Research/Comparable Books.md`, `01 Planning/Book Launch Plan.md` (formats, printers, dates) and everything in `Cover/`. Follow every rule in CLAUDE.md.

Job: **$ARGUMENTS**. With nothing given, start with the brief, or go on from where `Cover/` stopped.

This step plans the cover. A designer draws it. It never contacts, books or pays a designer, uploads a file, buys anything or publishes anything; those are the author's own actions. It draws no cover art: the wireframe it makes is plain type for checking size, not a design.

## The idea, in plain words for the author

A cover is an advertisement, not a piece of art. Most readers first meet the book as a small rectangle in a row of other books, about the size of a postage stamp, and decide in about three seconds whether it's for them. So the brief tells the designer what has to read at that size, and the concepts get judged by tests, not by taste alone. The postage-stamp and three-second tests follow a selfpublishing.com video on cover tests (viewed 2026-12-18); the checklist below is the toolkit's own wording.

## Brief

1. **Gate: the title and subtitle are final.** Check `Decisions.md`. If either is still open, stop and say so: every round of covers made before the words are settled is a guess. Offer to come back once they are.
2. **Ask only what the book folder doesn't already answer, one question at a time:**
   - The shelf: two or three store categories, and the books a reader will see beside this one.
   - Three covers the author likes, from any category, and what they like about each.
   - The colors that shelf is full of, and the color that will make this cover stand apart. Look at the comparable books' store pages to see; record each link and the date. Never copy a store's cover image into the toolkit or into a shared place. The author may save screenshots of their shelf into `Cover/Shelf/` for their own testing.
   - Brand colors and fonts, and any sibling book (a series, a companion, a fable edition) this cover must sit beside.
   - The one simple image, or none. One idea the reader gets at a glance.
   - Formats (paperback, ebook, audiobook, hardcover), trim, paper and printer(s), if the launch plan doesn't already say.
   - For the back: the hook line, any endorsements the author already has in writing, a short bio, and whether a headshot goes on the back.
3. **Write `Cover/Cover Brief.md`** from the [brief template](cover-brief-template.md). Fill its properties too (title, subtitle, cover author line, the subtitle words to pick out, colors, the image, trim): the sheet reads them. Copy the author's exact words for every line of cover text. Mark anything not yet decided `[DECIDE: ...]`, never a guess. Fill its hiring line: a book-cover specialist whose portfolio has covers in this book's category. Quote no prices; they change and vary too much to be useful.
4. **Write `Cover/Back Cover Copy.md`** with four sections, `## Headline`, `## Body`, `## About the author` and `## Endorsements`. Body: about 120 to 170 words, in the author's voice (use their `author-voice` skill if it exists), saying who the book is for, the problem, what changes, and the next step. Endorsements: only ones the author has in writing, word for word with the person's name and role; otherwise `[ENDORSEMENT NEEDED]`. Never invent praise. Run `python3 -I .claude/skills/check-chapter/ai_tells.py "$PWD" "Cover/Back Cover Copy.md"` and fix what it flags. Mark the note a draft until the author approves it.

## Sheet

Run `python3 -I .claude/skills/cover/cover.py sheet`. It writes `Cover/Shelf Test <date>.html`: the wireframe and every image in `Cover/Concepts/`, each at four sizes with the height of each line's capital letters in pixels, then a shelf row with the covers in `Cover/Shelf/`, in color and in gray. Tell the author where it is and what it shows: which lines still read at search-result and postage-stamp size, and which don't. A long subtitle that disappears at the small sizes is normal; the title has to carry those sizes, and the subtitle does its job on the store page, where the words that tell readers it's for them should be the ones that stand out. Store sizes vary by store and screen, so the four sizes are a guide.

## Specs

Run `python3 -I .claude/skills/cover/cover.py specs <pages> --paper cream|white --trim <trim>`. Take the page count from the newest print or review PDF in `Interior/Output/` if there is one, otherwise ask. It prints, as Markdown, the spine estimate and the full size of the print cover for each printer, then the ebook and audiobook cover sizes, each line with its source and the date it was checked. Paste it into the brief's specs section as printed. Tell the author plainly:

- The spine is an estimate. The final width comes from the printer's own cover template once the page count is final (after the copyedit and the back matter), and the designer builds on that template.
- The printer's template also places the barcode. Leave the area it names clear.
- If a printed date is more than a year old, check the source again before the designer starts, and change `SPECS` in `cover.py` if a number moved.

## Review (when the designer's concepts arrive)

1. Save each concept as a PNG or JPG in `Cover/Concepts/` and run the sheet again.
2. Check each concept against the seven checks, as a table in the brief's concept review section, pass or fail with one line of why:
   1. The title reads at postage-stamp size.
   2. Three bands: title large at the top, one image or none in the middle, author name in the bottom third.
   3. One simple image, or none.
   4. Two or three colors that work together, and the cover still reads in gray.
   5. Nothing above the title: no sticker, badge or praise from someone the reader doesn't know.
   6. Clear in three seconds: what it's about and who it's for.
   7. It stands apart from the shelf row, and from any sibling book.
3. Set up the three-second test: ten people who match the reader, each shown the shelf row for three seconds, then asked which one they'd click, what it's about and who it's for. Write their words down. The author or their team runs it; Claude never contacts anyone.
4. The author chooses. Record the choice and the reason in `Decisions.md`.

## When finished

Update the Publishing and launch section of `00 Start Here.md` and `01 Planning/Book Status.md` with the cover's status, the files in `Cover/` and the next cover action. If a launch plan exists, update its cover line or task; don't change its dates. Add confirmed decisions to `Decisions.md` and one line to `01 Planning/Session Log.md` (date | job | what was done | where it stopped | next). Then tell the author in three lines or fewer what you did, where the files are and what comes next.
