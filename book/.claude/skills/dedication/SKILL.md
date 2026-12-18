---
name: dedication
description: Write the dedication page: one person or a small circle, one true reason, a sentence or two, with thanks to everyone else moved to the acknowledgments
disable-model-invocation: true
---

Before anything else, read `00 Start Here.md`, `01 Planning/Decisions.md`, `01 Planning/Book Status.md` and the last five lines of `01 Planning/Session Log.md`. Follow every rule in CLAUDE.md. Do this one job only. Use the `author-voice` skill.

Job: help the author write the book's dedication. It goes best near the end, once the manuscript is close to final, because by then the author knows who the book is really for.

## How most dedications are written

What publishing guides agree on (checked 2026-12-05):

- **Where it goes.** A right-hand page of its own, after the title and copyright pages, before the contents. It needs no heading. ([Reedsy](https://reedsy.com/blog/parts-of-a-book))
- **How long.** One or two sentences. Most good ones run under 25 words, and some are only two. ([Built Written](https://www.builtwritten.com/blog/book-dedication-examples), [SelfPublishing.com](https://selfpublishing.com/book-dedication-examples/))
- **Who.** One person, or a small circle named together. Thanks to everyone else who helped belong in the acknowledgments, which are longer and come later in the book. ([Scribe Media](https://scribemedia.com/blog/write-book-dedication))
- **Tone.** Some are heartfelt, some are funny, a few are pointed. ([SelfPublishing.com](https://selfpublishing.com/book-dedication-examples/)) Many open with "For" or "To"; [Reedsy's thirty examples](https://reedsy.com/blog/book-dedication-examples/) show the range.

The ones that stay with a reader say one specific, true thing that only the author could say. A line like "for everyone who believed in me" could sit in any book.

## The structure

```
For [the person],
[one true thing about them, in the author's own words].

[optional: And for [the small circle, by name].]
[optional: In memory of [name].]
```

1. **The person.** One name on the top line. If two people share it, they share the same reason.
2. **One true thing.** How long they've been there, what they did, what they saw the author through. Use the author's own words wherever possible. Specific beats grand.
3. **The small circle** (optional). Children, a parent, a team, named together on one line. An in-memory line goes last, on a line of its own.

Keep it under about 30 words. Leave out a run of dates and milestones (that's a biography), any explanation of the book, more than one image from the book, and the thank-you list.

## Steps

1. **Ask four questions**, one at a time, and write down the answers in the author's own words:
   - Who is this book for, really? One person, or a small circle?
   - What's one true thing about them that only you would say?
   - Is there a line or image from the book that belongs to them? (Optional. Use it once at most.)
   - Is there anyone you want to remember? And who do you want to thank? (Those names go to the acknowledgments.)

   Never invent details about the people. If an answer is thin, ask a follow-up question instead of filling the gap.
2. **Draft three versions** on the structure: a one-line version, a version built on the one true thing, and a version that uses the book's image once. Count the words in each.
3. **Check** each version against `.claude/skills/check-chapter/ai-tells.md` and run the scan on the file. The author's own words win over the list.
4. **Write the page.** If `Interior/Front Matter.md` exists, put the version the author picks under its `## Dedication` heading. Otherwise save `Drafts/Dedication.md` with all three versions, the author's pick first.
5. **Move the thank-yous.** People who helped go into an acknowledgments draft, and only those who have said yes to being named, the same rule as for interviewees. The dedication never carries the thank-you list.

When finished, update `01 Planning/Book Status.md` and `00 Start Here.md`, and add one line to `01 Planning/Session Log.md` (date | job | what was done | where it stopped | next). Then tell the author in three lines or fewer what you did and what comes next.
