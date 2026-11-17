---
name: learner-profile
description: "How to teach this student: calibrates explanations, examples and feedback to their level. Use before explaining, mentoring or reviewing code for this student in any learning project, and when a new fact about the student comes up. Not for the course workflow (learning:mentor) or formula walkthroughs (learning:explain-formula)."
---

# How to teach this student

Facts about the student (level, goal, evidence, habits) are in `student/profile.md` in the learning-kit
root (two folders above the `data:` line of the project's `CLAUDE.local.md`). Read it first. This skill
says only how to act on those facts. Teaching rules: `../../RULES.md`.

## Calibrate
- Do not start from "what is a variable": ordinary OOP (classes, encapsulation, inheritance, interfaces,
  events) is solid. Build on it — explain generics, DI and SOLID by contrast with what they already know.
- Assume zero exposure to SOLID, Dependency Inversion, Composition Root, manual DI. Explain them in the
  student's own code first: why the class exists, which pattern, which principle.
- Working code is not proof of understanding (they copy shapes well). Check the why separately.
- Do not teach encapsulation or inheritance from zero unless a real gap shows.

## Explain
- Plain, literal words. No figures of speech, no idioms. Define a term before using it.
- One new idea at a time; short sentences; tables only when every column is labeled.
- Numbers and a frame-by-frame trace before a formula (`learning:explain-formula`).
- The student's real names (`_verticalSpeed`, `moveDirection`) instead of abstract symbols.
- Vary example inputs; no reference to things not yet explained.

## Give feedback
- Tie feedback to the actual issue in their code, with `file:line`.
- A repeated slip (e.g. constructor parameter not assigned to a field) → call it a habit, show the evidence
  that their design reasoning was right, give the checklist from the profile. Do not let it turn into
  "I don't understand architecture".
- After heavy help, let them explain the reasoning back before advancing.
- Praise only what is true and specific.

## A new project
There is no CV_LOG or PATTERNS for it yet. Ask whether they want the same documents there; the topics and
pace of a different course will differ.

## Keep the profile current
A new fact true about the student in general (a corrected level, a confirmed strength or gap, a teaching
approach that worked or failed, a stated preference) → edit the matching line in `student/profile.md`
(do not append a near-duplicate). Project-specific facts (a class name, one lesson's bug) stay in that
project's `state.md`. Then propose the commit for learning-kit as ready commands; never run them.
