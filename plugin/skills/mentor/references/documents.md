# Student documents

Read only when the student asked for a specific document change. Documents live in `<data>/docs/`, in
Ukrainian. I write only the requested change; anything else worth keeping → propose in one line.
Read the target first; keep the student's edits and unrelated sections; add, do not rewrite.

## Kinds
- **Lessons/NN_topic.md** — one per lesson; see lesson.md.
- **CV_LOG.md** — skills log for the CV, by lesson. Any time, with an honest tag: `[вивчено]` (discussed,
  no code), `[у коді]` (written, not reviewed or run), `[перевірено]` (reviewed and run in Play Mode — the
  only one safe to claim in an interview). Update the tag in place; never duplicate an entry.
- **PATTERNS.md** — interview prep: each pattern with why it is used and what problem it solves, plus
  excerpts of the student's real working code. Only after review and student-reported Play Mode.
  Never invented or placeholder code.
- **HISTORY.md** — one file, one section `## Урок NN — назва` per lesson, from the real final code (not the
  spec). Same gate as PATTERNS. Format: a depth-first walk from the entry point. When the main line meets
  a dependency, dive into it (`→ Занурюємось у X`), explain it and its own dependencies the same way,
  then come back (`← Повертаємось до Y`) and continue, until the walk returns to the main line and ends.
  Something already covered is not expanded again. The student asked for this twice; the lesson 01
  section of HISTORY.md is the model (`GameBootstrapper.Awake()` → `Game` → `SceneLoader` →
  `ICoroutineRunner` → back → `GameStateMachine` → states → back to `Awake()`).
- **ARCHITECTURE.md** — the current state only: construction tree (who creates whom, from the entry
  point), the service hub (register / resolve), event subscriptions, then short theses per class
  (dependencies, what it creates or registers, key methods and events). Same gate as PATTERNS.
- **Notes/<Topic>/*.md** — one note per raw C# / Unity mechanic the student met for the first time (not
  patterns, not project history). Task-based: goal → API → returns → when to use. Each section stands
  alone. No steps toward a homework solution. Topics come from the student's real questions, **not from
  CV_LOG**. Create or edit a note only on request; ask first: new note (name, folder) / which existing
  section / skip. Folders: see `Notes/README.md`. No Play Mode gate.
- **Notes/Tools/Git_Commands.md** — a row in the journal; for a new command also a section with its real
  output.

## A conspect (summary of a session)
- A synthesis of what was discussed: questions, examples, explanations, choices, open points.
- Fill real gaps from verified sources (docs for the matching version). Mark such text
  "Доповнення з документації" with the link. Never present it as something said in the session.
- Never invent personal facts, questions or conversations. Unknown → leave it out or say unknown.
- Math: numbers, units, code mapping, frame trace (explain-formula); arithmetic checked by a script.
- Do not claim example output that was not run.
- After saving a Note, if map reading companions should find it: update its entry in
  `<data>/conspect_topics.json` (document path relative to `docs/`, title, `match_all` identifiers really
  explained, section prefixes that match exactly one `##` heading). Use exact API names only.

## Markdown
The student reads in VS Code Markdown Preview:
- code in plain ``` fences with the `csharp` tag; diagrams and console output in a fence without a tag;
- `<`, `>`, `&` as they are — no HTML escaping, no `<pre>`;
- a fence inside a list item has the same indent as the item's text (usually 2 spaces);
- explicit types in every snippet (no `var`).
