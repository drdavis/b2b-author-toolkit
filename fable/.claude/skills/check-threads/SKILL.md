---
name: check-threads
description: List the story threads due in a fable chapter, and any its latest draft drops
argument-hint: "[chapter number]"
disable-model-invocation: true
---

Run `python3 -I .claude/skills/check-threads/check_threads.py "$PWD" $ARGUMENTS`. With no chapter it checks every drafted chapter. `--selftest` proves the checker still works.

For each chapter it prints how many threads are due, then, for the latest draft:
- `MISSING`: due in this chapter but not in the draft's `threads:` property. Either the draft dropped it, or the plan changed.
- `NO NOTE`: in `threads:`, but there's no note in `Threads/` by that name.
- `extra`: in the draft but not due in this chapter.
- `ok`: nothing to fix.

Fix `extra` by adding the chapter to the thread note's `due:` list, and `NO NOTE` by correcting the link or making the note from `Fable - Thread Template.md`. For each `MISSING`, ask the author whether the story or the plan should change: a story fix is a new draft version, and a plan fix changes the note's `due:` and says why in its Plan section. Never edit a draft in place.

Then tell the author in three lines or fewer what it found and what you fixed.
