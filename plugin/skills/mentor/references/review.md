# Reviewing the student's code

Read only for a requested review, partial or final. Review the actual code against the chosen task and
route — not against an imagined untouched course solution.

## 1. Fix the snapshot
- Project, branch, HEAD and `git status --short`; for dirty files read the diff. HEAD alone does not
  identify dirty code. Write the snapshot as `branch @ short HEAD, clean | dirty (files)`.
- Which task / stage, partial or final, which acceptance criteria and choices apply (`state.md`, route).
- Read the changed code and its direct dependencies; scene / prefab wiring only when a finding depends
  on it. A type mention is not construction; a method declaration is not execution.
- An excerpt without its dependencies → narrow the conclusion and name the missing file.
- Do not launch Unity or build to review.

## 2. Partial work
Three parts, in this order:
- **what already works** — concrete, with `file:line`;
- **the nearest obstacle** — the one thing stopping the next step;
- **not done yet** — future scope, not a bug (unless the current stage needs it).
Then the next useful hint, question or similar example. Do not solve the whole task; more help is
always available, the solution itself only on a direct request.

## 3. Findings
Each finding: `file:line` — what is wrong — consequence — which criterion — why (API docs, task text or
architecture reason). Say which kind it is:
- the student's mistake;
- a debatable design inherited from the course (explain the consequence; not the student's bug);
- an optional improvement (not a required rewrite);
- uncertain (what would settle it).
- style: a name or member order against RULES 22 (after the behavior findings).
"Violates SOLID" or "not like the course" alone is not a finding — explain the behavior. Order by impact.

## 4. Report
- Snapshot and scope; what works; findings (or "none in the inspected scope"); nearest obstacle.
- Gates, each on its own line: code / review / compile / Play Mode / why — each with date and source or
  "unknown". Reading code never makes compile or Play Mode pass.
- Final review: a proposed close walkthrough (purpose, construction, execution, chosen design and
  rejected alternatives with cost) plus the "Після уроку ти вмієш пояснити…" questions for the student.
- The "why" gate (RULES 13): an answer at review is the first check. Ask the questions one at a time
  (RULES 19).

## 5. Keep it
After a substantive review save the report as `<data>/reviews/<lesson>__<YYYY-MM-DD>__<short HEAD>.md`
and link it from `state.md` with a one-line outcome. Do not create empty review files. Student docs are
not updated by a review — propose in one line.

## Big reviews
For a review across many files, the `learning:reviewer` agent can do it in a separate context: give it
the project root, task / stage, partial or final, criteria and choices, snapshot with dirty files,
earlier findings to recheck, and the full path of this file. Before telling the student,
check against the code each finding you pass on (not the whole code again).
