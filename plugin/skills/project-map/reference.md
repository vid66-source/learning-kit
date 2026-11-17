# Project map — reference

## What the tool does
`project_map.py` (standard library only) reads `.cs`, `.unity`, `.prefab`, `.asset`, `.meta` files of the
source root (skips `.git`, `Library`, `Temp`, `obj`, `bin`, `node_modules`, `Packages`, symlinks) and writes:
- `map.json` — files with byte hash and source, declared types, lexical candidates (creation, calls, event
  subscriptions, declared types, base lists) with `name-candidate` / `ambiguous` / `unresolved`, Unity GUID
  wiring; `snapshot` = hash of sorted paths + byte hashes (dirty and untracked files included);
  `project`, `captured_at`, `source_revision` (commit, subject, branch, dirty) from read-only git.
- `index.html` — one offline page (the source is embedded: keep it private); `map.html` — identical copy
  for old bookmarks.
- With `--topics`: `reading.json` + `notes/*.html` — the student's notes rendered next to matching code.
- With `--update`: `semantic.json` carried from the previous map.
It never runs project code. Comments and strings are masked; the index is lexical, not a compiler:
overloads, namespaces, partial / generic types, reflection and dynamic links need manual checking.

## semantic.json
```json
{
  "snapshot": "copied from map.json",
  "responsibilities": [
    {"text": "Awake створює Game.", "status": "observed",
     "parts": [{"text": "Awake", "refs": [0]}, {"text": " створює Game."}],
     "evidence": [{"file": "Assets/CodeBase/Infrastructure/GameBootstrapper.cs", "line": 12}]}
  ],
  "relationships": [],
  "scenarios": [],
  "roadmap": [],
  "flow": {"width": 1200, "height": 800, "description": "…",
           "nodes": [{"id": "boot", "file": "…", "line": 12}], "edges": [{"from": "boot", "to": "game"}]}
}
```
- `status`: `observed` (visible in the code), `inferred` (concluded from facts — say why),
  `unresolved` (not enough evidence), `planned` (future work), `stale` (carried by `--update`, the
  evidence file changed — check by hand).
- `evidence`: existing `file` + `line` in this snapshot (validated). `parts` concatenated must equal `text`;
  `refs` are indices into `evidence` and put `[file:line]` right after that part.
- Sections: **responsibilities** (what each file / class is for), **relationships** (verified creation,
  calls, inheritance, injection, events with their conditions), **scenarios** (entry point → ordered calls →
  "→ занурення" into a dependency → "← повернення", conditions, unresolved runtime links; keep order),
  **roadmap** (done / current / planned with its basis: the code and `state.md`; no invented plans;
  optional `"lesson": "04"` or a range `"00–04"` ties the item to a lesson).
- `flow`: the execution / dependency diagram; nodes with file and line, labeled edges. Never build it from
  name matches alone.
- Only the snapshot of the notes' own map is accepted; old notes are never reused silently — use `--update`.

## Page contract (checklist)
- [ ] Header and browser title: project, commit subject + short hash, branch, clean / dirty, snapshot.
- [ ] IDE tree: each folder once, own folding; types folded under their file (separate arrow); search
      across paths and types; clearing search restores folding.
- [ ] Highlighted C# (keywords, types, strings, comments, numbers), exact source text; a file link scrolls
      to the file, a type / `file:line` link highlights the exact line, also when clicked twice.
- [ ] Explanations as cards with short paragraphs and term colors; `[file:line]` right after the word.
- [ ] Four separate panels: scenarios, responsibilities, relationships, development; status legend.
- [ ] ↑ always to the top; ← back to the reading place saved when a source link was followed from an
      explanation or the diagram; hidden when there is no bookmark.
- [ ] "Мапа" toggles the flow diagram in place (pressed state); "Пояснення" opens and scrolls to the
      explanations; starts at 70 %, zooms down to 25 %, keeps the center; nodes open source with return.
- [ ] With `--state`: a course card first in the development panel — lesson, gates from state.md (date),
      count of roadmap items of that lesson, and the note that the map proves no compile / Play Mode.
- [ ] Self-check toggle (pressed state, off on first visit): hides each step's explanation and shows its
      title, "поясни своїми словами" and a per-step "Показати пояснення".
- [ ] Panels, tree folding, diagram visibility and self-check kept in localStorage per map; the page works when storage
      is blocked or broken.
- [ ] Reading companions below the selected code, open the exact note section; hidden for unmatched files.
- [ ] Structural relationships panel last; Unity GUID references in their own disclosure; limits listed.
- [ ] Works offline from the folder; Ukrainian text without broken characters.

## Tests
From `<tools>`: `python -m unittest test_project_map test_project_map_notes test_lint_layer` and
`node test_project_map_ui.js <map>/index.html`. A change to the tool or template comes with its test.
