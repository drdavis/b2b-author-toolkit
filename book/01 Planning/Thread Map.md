---
type: note
tags: [book, planning, editing-loops]
---

# Thread Map

**Summary**: Every idea, term, person and promise the book opens: where the reader meets it, where the book closes it, and the words that mark it. Loop 3 (`/edit-threads`) reads these tables to check that every thread closes, and that a thread coming back after a gap reminds the reader what it is. Loop 1 (`/edit-clarity`) gives the cold reader the rows that open before the chapter it reads, as what the reader already knows.

---

The first `/edit-threads` run fills this in: Claude scans the drafts and proposes the rows, and you correct Opens and Closes. After that, add a row whenever a chapter introduces something the reader will need again.

How to read a row:
- **Opens**: the chapter where the reader meets it and it's explained. P = Preface, 0 = Introduction.
- **Closes**: the chapter where it's resolved or last needed. Blank means the last chapter.
- **Phrases**: the words that mark a mention, separated by semicolons. All lowercase matches any case; a phrase with a capital (a name, an acronym) matches only as written.
- **Reminder words**: words that count as a reminder when it returns after a gap, such as a person's role. Optional.
- **Not**: wordings to avoid, so a term stays the same everywhere. Optional.
- **Gap**: how many chapters in a row can go without it before a return needs a reminder. Blank means 2, so an idea in Chapter 3 that comes back in Chapter 6 needs one.
- **Kind** and **Meaning**: what it is, in a line.

A row looks like this (example only, not a real thread):

```
| The pricing floor | idea | the number below which you don't take the work | 2 | 9 | pricing floor; your floor | the number below | price floor | | |
```

## Ideas, frameworks and promises

| Thread | Kind | Meaning | Opens | Closes | Phrases | Reminder words | Not | Gap | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

## People

A person is a thread too. After a gap, they need their role again; the role goes in Reminder words. Closes is the last chapter they appear in.

| Thread | Kind | Meaning | Opens | Closes | Phrases | Reminder words | Not | Gap | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
