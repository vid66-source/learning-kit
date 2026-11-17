---
name: project-map
description: "Builds a saved, offline, navigable map of a C# / Unity project snapshot: IDE tree, highlighted source, evidenced explanations, execution scenarios ('занурення / повернення'), a flow diagram, reading companions from the student's notes. Use when the student asks for a project map, an architecture or execution walkthrough, or to update an existing map ('зроби мапу', 'онови мапу'). Not for ordinary lessons or code review (learning:mentor)."
---

# Project map

Generate only on request. Never change the project or student documents to make a map. Explain the
result to the student in Ukrainian. A map is a reading aid: it proves no compile, Play Mode or progress.

Paths: `<tools>` = `../../tools` relative to this skill's folder; `<data>` = the `data:` line of the
project's `CLAUDE.local.md` (no line → offer "підключи навчання"); `<project>` = the project root.

## Commands (python with `-I`)
- **New map with reading companions** (folder name is automatic: `<id>__YYYY-MM-DD__<commit7>__<slug>`,
  or `…__working__<snapshot8>` for a dirty tree):
  `python -I <tools>/project_map.py <project> --project <id> --out-parent <data>/maps --topics <data>/conspect_topics.json`
- **Update from the previous map** — the main way: add `--update <data>/maps/<previous-folder>`.
  Semantic items whose evidence files have the same byte hash are carried over unchanged; the others get
  status `stale` (old status in `previous_status`, changed files in `stale_files`). The flow diagram is
  carried (nodes in changed files marked `stale`) or, if a node points outside the new snapshot, moved
  to `stale_flow`. The command prints `carried` / `stale` counts.
- **Course gates** — always add `--state <data>/state.md`: the development panel shows the current lesson
  and its gates (from state.md, saved as `course.json`) and counts roadmap items with that `lesson`.
  The map never claims compile or Play Mode itself.
- **Self-check** is built into every new page: "Самоперевірка" hides each scenario step's explanation
  until the student has explained it and opens it. Suggest it when the student re-learns the code.
- **Semantic notes onto an existing snapshot**: `--notes <map>/semantic.json --out <new sibling folder>`
  (the saved project, date and revision are kept).
- **Refresh reading companions only**: `python -I <tools>/project_map_notes.py <map> --index <data>/conspect_topics.json`.
- An existing output folder is refused; saved maps are never overwritten.

## After an update
1. Go through every `stale` item (list from the command output): read the changed code, fix the text and
   evidence (`file`, `line`, `parts` refs), set the real status, delete `previous_status` / `stale_files`.
2. Repair `stale_flow` into `flow` if present. Add items for new code.
3. Regenerate with `--notes <map>/semantic.json --out <sibling>`; check the page in a browser.
4. Add a row to `<data>/maps/README.md` (folder, source, snapshot, what changed); one map pointer in
   `state.md` only if it matters for the course.

## Writing semantic.json
Schema, statuses and the page contract: [reference.md](reference.md). The text is Ukrainian; every
substantial claim carries `[file:line]` right after the word it supports (via `parts`). Use lexical
candidates from map.json as leads, never as facts — check the code, scene and prefab wiring.

## Check before telling the student
- `node <tools>/test_project_map_ui.js <map>/index.html` passes.
- In a real browser: tree and search, a source link highlights its line, ↑ goes to the top, ← returns
  to the reading place, the "Мапа" diagram opens, zooms and its nodes open source, self-check hides and
  reveals steps, the course card shows the gates.
- Say what was checked and what was not.
