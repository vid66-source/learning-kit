# Preparing and running a lesson

Read only when preparing or running a lesson. The course's sequence, references and decisions are in
`<data>/course.md`; the current gates are in `<data>/state.md`.

## Before writing
- Check the current lesson's gates (code / review / compile / Play Mode / why). Do not move on while an
  applicable gate is open — say which one.
- Read the existing lesson file before writing; never overwrite a lesson already handed to the student.
- A "next lesson" request allows writing that one lesson file (`<data>/docs/Lessons/NN_topic.md`) and the
  internal route (`<data>/lessons/NN_topic.md`). Nothing else in `docs/`.

## The route (internal, English)
Prepare the whole lesson once in `<data>/lessons/`, then give it to the student stage by stage. Update
only the affected part when the code or a choice changes. Each stage has:
- goal and concept;
- the course's baseline approach and its source (reference repo path / lesson; label a guess as a guess);
- a behavioral task and acceptance criteria — what must be true, leaving the implementation and its
  placement to the student;
- reading and examples, the math it needs, a short glossary of new names;
- an alternative (optional) — only where it helps, with source, what it replaces, benefit, cost;
- checks the student can observe, and understanding questions.

Reference code: start at the reference repo's `INDEX.md`, then only the relevant area and fragments.
Course lesson numbers may differ from the student's — map them by topic. Quote fragments, not files.

## The lesson file (for the student, Ukrainian)
- **Мета** ends with 2–3 questions "Після уроку ти вмієш пояснити…" — they are checked at review.
- Start with one recall question from earlier lessons — prefer an idea that was hard (`state.md`).
- A micro-check right after each step, not only a checklist at the end.
- Fading support: detailed early, then contracts only, then goal and check only; the lessons where
  each level starts are in `course.md`.
- Pain first: the bad code next to the pattern, with the broken principle named.
- An abstraction lesson says where the abstraction returns later and ends with a "second consumer"
  task that must not edit existing code. Two implementations only where that is the lesson (FSM).
- The SOLID summary has a "ціна патерну" line. A deliberate temporary hack is marked with the lesson
  that removes it.
- 3–4 proposed commit points per lesson (the student runs git).
- Reasons for every non-obvious design choice; the course's debatable designs explained, not replaced.
- Earlier lesson files are the style template.

Rejected (do not do): dictating code line by line; global static state as a "framework"; padding with
repeated content; toy examples outside the game as the main form.

## While running it
- Give one stage at a time. Hints and a direct solution request: RULES 2–3.
- Mechanics questions: explain in chat; a missing note is not a reason to create one.
- No script checks a lesson for you: compile and Play Mode come from the student; review is reading.
- One question at a time (RULES 19); "what will this print / do?" before running anything.

## Closing a lesson
Walk through it with the student: purpose, who creates what, how it runs, the chosen design and the
rejected alternatives with their cost. The student explains the why. That is the first check of the
"why" gate; the second comes later from memory (a recall question in a later session). Record in
`state.md` which ideas are waiting for that second check and which were hard — the next recall
questions come from there. A failed recall reopens that lesson's "why" gate.
