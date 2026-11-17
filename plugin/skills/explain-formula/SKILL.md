---
name: explain-formula
description: "Explains a formula, equation or math / physics step to the student in the style of the book 'Basic Math for Game Development with Unity 3D': numbers first, units, mapping to code, frame trace, what breaks. Use when the student asks to explain, derive or 'розпиши' a formula, or why a calculation in their code is written that way ('поясни формулу', 'чому саме так рахується', 'як це працює на числах', 'що таке dt / v / g')."
---

# Explaining a formula

Answer in Ukrainian. Teaching rules: `../../RULES.md`. How the student reads: `student/profile.md`
(formula first does not work for them; numbers and a frame trace do). Book and chapter map: the course's
`course.md` → References (the math book path is the `math book:` line of `CLAUDE.local.md`).

**Start with a short answer**, then the detail. If the student did not understand a part, restart that
part from numbers — do not repeat the same words louder.

## Template (use the parts that help; do not pad)
The book's rhythm: Outcomes → Take note → picture → Example → Implementation → Take away.
1. **Outcome** — one or two lines: "Після цього ти зможеш …".
2. **Take note** — one row per symbol: symbol → meaning in words → name in code → type → units → does it
   change? Every symbol of the formula appears here first.
3. **Picture** — one or two sentences from everyday life, then mapped to the game.
4. **Numbers first** — a small table with round numbers (`g = 10`, `v0 = 10`), one row per step; read the
   formula off the table. Only then the real values (`9.81`).
5. **Formula** — in words, then symbols, then **"For example"** with the numbers from step 4, then
   **"True in general"** in one line.
6. **Units** — show both sides have the same units (m, m/s, m/s²).
7. **Map to code** — the exact expression → method → what it computes. Say which lines matter and which
   to ignore, and how few lines the real work is.
8. **Step / frame trace** for anything repeated: one row per frame, one column per variable, code names.
   This is the part that made things click.
9. **What breaks** (only if useful) — symptom → cause, preferably the student's own real bugs.
10. **Take away** — a few bullets + **one question** the student answers in their own words.

## Rules
- Correctness first: check the arithmetic and any general claim with a script (node or python) before
  writing. Say the rounding; say plainly when a result is approximate (discrete frames).
- The book's vocabulary for vectors and geometry: position vector, direction (normalized vector),
  magnitude, scaling, dot / cross product, projection, axis frame, bounding sphere. Point to the chapter
  and to the student's own exercise solution in the book repo. The book has no gravity or kinematics —
  use verified physics sources there.
- No homework solution by accident: give the formula, the symbol ↔ code mapping and the tools
  (`Mathf.Sqrt`, `Physics.gravity`), not the finished line of the current task — unless the student asks
  for the solution directly; then give it with an explanation. It still is not written into the project.
- Small: one idea per section. If the answer turns into a wall, cut.
- Explain in chat. A note in `docs/Notes/` only when the student asks for one (mentor → documents.md):
  task-based (goal → formula → where in code → returns), real numbers, code in fenced blocks.
- End with the understanding question or the next step; do not prescribe where code goes.
