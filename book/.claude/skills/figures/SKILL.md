---
name: figures
description: Find where a chapter needs a figure, plan it, and draw it in black and white at print size. Works for a nonfiction book, a business fable, or both, with each fable figure paired to the nonfiction figure that shows the same model
argument-hint: "[chapter number, or fable and a chapter number]"
disable-model-invocation: true
---

Before anything else, read `00 Start Here.md`, `01 Planning/Decisions.md`, `01 Planning/Book Status.md` and the last five lines of `01 Planning/Session Log.md`. Follow every rule in CLAUDE.md. Do this one job only. Also read `01 Planning/Figures Plan.md` (if it's missing, create it from the shape in step 2) and the latest draft of the chapter in hand. If the chapter has no draft yet, read its chapter note's `## Brief` and stop after step 2: figures are drawn from a draft, so the words on them match it.

Job: figures for chapter **$ARGUMENTS**, one chapter per run. If no chapter was given, list the figures in the plan that are still `planned`, recommend the chapter where a figure would help the reader most, and stop.

## Which book

The top of the Figures Plan says which books the author is writing and where each one's folder is. If it doesn't say yet, ask once: a nonfiction book, a fable, or both, and where each book's folder and drafts are. Write the answer at the top of the plan.

- `/figures 3` is chapter 3 of the book in this folder.
- `/figures fable 3` is chapter 3 of the fable, when the author writes both. Its drafts are in the fable folder (`Drafts/Fable Ch03 v2.md` if it was made with the fable edition). Only read in the fable folder; the plan and every figure live here.
- In a fable folder on its own (no `01 Planning/`), the plan is `Fable - Figures Plan.md`, figure files start with `Fable`, and `Fable - Start Here.md` stands in for Start Here, Book Status and the Session Log.

The first time figures are drawn, settle the house style with the author: the font, the print width (the width of the text block on the printed page; 4.6 in is common for a 6 by 9 in book), and whether grays are used for shading. Add it to `01 Planning/Decisions.md`. Every figure after that follows it, in both books.

## 1. Find where a reader needs to see something

Read the chapter and list the places where a picture would do what the words can't:

- **In a fable:** something in the story the reader should be able to picture. A list a character writes, a card, a page of notes, a chart on a whiteboard, a sign on a wall. The figure is that object, as the character would have made it.
- **In nonfiction:** a model (the parts and how they relate), a sequence (steps in order), or a worksheet (something the reader fills in).

Add nothing where the text already does the job. If a figure would only repeat a paragraph that reads clearly, leave it out. A good test: would the reader turn back to this page to look at it again? Most chapters need one figure or none. If the plan already has a figure that shows the same idea, point back to it instead of drawing another.

Show the list (where, what it shows, its type, and why the text needs it) and ask which to keep. Nothing is drawn until the author says yes.

## 2. Check the figure plan

Add each figure the author kept to `01 Planning/Figures Plan.md`, or update its row. Number nonfiction figures by chapter and order (`3.1`, `3.2`) and fable figures the same way with `Fable` in front (`Fable 2.1`). Where it goes names the paragraph by its first few words, so it can be found in any version. The status runs `planned`, `drawn`, `checked`, `placed` (in a draft).

```markdown
---
up: "[[00 Start Here]]"
type: control
tags: [book, control]
---
# Figures Plan

Books: nonfiction in `[folder]`, fable in `[folder]` (keep the ones the author writes)
Print width: [4.6] in. Font: [font]. Grays: [yes, for shading | no]

| No. | Shows | Where it goes | Caption | Type | Pair | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 3.1 | The four steps, in order | Ch3, after the paragraph that begins "Every week starts..." | The weekly plan, one step at a time | diagram | Fable 2.1 | checked |
| Fable 2.1 | The card the owner writes the plan on | Fable Ch2, after "She turned the card over" | The plan on the card | drawing | 3.1 | checked |
| Fable 4.1 | The sign over the shop door | Fable Ch4, after "Nobody read the sign" | The sign | drawing | story only | planned |

## Notes
```

The type is `drawing` (an object from the story), `diagram` (a model or a sequence) or `worksheet` (the reader fills it in).

## 3. Pair the two books

Skip this step if the author writes only one book.

For each fable figure, find the nonfiction figure that shows the same model. The fable's chapter map says which nonfiction chapter each fable chapter draws from. If that nonfiction figure isn't in the plan yet, add it as `planned`. Put each one's number in the other's Pair column.

Draw a pair once, in the nonfiction layout, so the two books look like one family and a reader of one recognizes the figure in the other:

- The fable figure is the layout with the character's details filled in. Those details go in one group, `<g id="filled-in">`, and nowhere else.
- The nonfiction figure is a copy of the same file with that group deleted and nothing else changed. The nonfiction book can use it blank, or with the reader's details or a worked example in its own `filled-in` group.

A fable figure that teaches nothing from the method (the sign over the door) gets `story only` in the Pair column and is drawn on its own.

## 4. Draw it

**Remaking a figure that already exists?** First copy every file you're about to change into `Figures/Before YYYY-MM-DD/`, with today's date, unchanged, so the author can lay the old and new side by side. Add a line under the plan's Notes: what changed and where the before-copies are.

Draw each figure in code, as an SVG file in `Figures/`: `Figures/Figure 3.1 - Weekly plan.svg`, `Figures/Fable Figure 2.1 - The card.svg`.

- **Size.** A `viewBox` 660 wide (it prints at the print width in the plan), as tall as it needs.
- **Black and white.** Black lines and type on white. Grays only for shading, and only if the house style uses them. No color, gradients, shadows, pictures or screenshots.
- **Type and lines.** One font, set in the house style. At least 16 px type and 1.5 px lines at 660 wide; step 5 explains why.
- **Readable by the check.** Set `font-size`, `stroke-width`, `fill` and `stroke` as attributes on each element or its group. No `<style>` block, CSS classes, or `scale` and `matrix` in a `transform`.
- **One line of words per `<text>` or `<tspan>`.** SVG doesn't wrap, so break long lines yourself.
- **The caption and the number** go in the plan and under the figure on the page, not inside the SVG.
- **A drawing from a fable** shows the object, simply, with its words on it: the card, not the person holding it. No faces or rooms.

The words on a figure:

- **In a fable,** every word on the figure is copied from its chapter, exactly as the character wrote or said it. If the figure needs a word the chapter doesn't have, the chapter changes first: add the change to the chapter note's `## Still needed` list for the next `/revise`, and leave the figure without it until then.
- **In nonfiction,** every word matches the chapter's own terms: the framework's names, the step names and labels, spelled and capitalized the way the chapter has them. Plain instructions on a worksheet ("Write your answer here") are fine.

Never edit a draft. Where each figure goes is in the plan; `/revise N` puts the figure (`![[Figure 3.1 - Weekly plan.svg]]`) and its caption into the next version.

## 5. Check it at print size

Type has to be at least 8 pt and lines at least 0.75 pt once the figure is printed. A point is 1/72 of an inch, so the minimum depends on how wide the figure prints: a 660 px wide figure printed 4.6 in wide has about 143 px to the inch, so it needs 16 px type and 1.5 px lines. Printed narrower, it needs more. The check works it out:

```
python3 -I .claude/skills/figures/check_figure.py "Figures/<file>.svg" --chapter "<latest draft of the chapter>" --width <print width>
```

It prints `[]` when the figure passes. Otherwise it lists type or lines too small to print, colors, pictures or screenshots, prices, menu paths, anything it can't read, and every line of words it can't find in the chapter. Fix everything it lists and run it again.

- **In a fable,** every "not in the chapter" line must be fixed, from the chapter's own words.
- **In nonfiction,** each "not in the chapter" line is either a term to change to the chapter's word, or plain worksheet instructions. Say which for each one.
- **Durability.** No screenshots, menu paths or prices in print, as CLAUDE.md says. The check catches pictures, prices and menu paths; look yourself for anything else that will date, such as a product's name or a year.
- **A pair:** run the check on both files, then `diff` them. Only the `filled-in` group may differ.
- **Look at it.** If you can make an image of it (on a Mac, `qlmanage -t -s 1200 -o "$TMPDIR" "Figures/<file>.svg"`), read the image and check that nothing overlaps or runs off the edge. If you can't, tell the author to open it in Obsidian and look.

When it passes, set its status to `checked`.

When finished, update the Figures Plan, then `00 Start Here.md` (Next in order: `/revise N` to place the figures) and the chapter's row in `01 Planning/Book Status.md`, and add one line to `01 Planning/Session Log.md` (date | job | what was done | where it stopped | next). Then tell the author in three lines or fewer what you drew, where it is, and what comes next. Obsidian shows SVG files, so they can open them right there.
