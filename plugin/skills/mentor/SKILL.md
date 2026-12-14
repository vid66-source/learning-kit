---
name: mentor
description: "Mentors the student in a learning code project: resume where they stopped, continue a pending discussion, prepare the next lesson as a spec, review partial or finished code, write a student document they asked for, connect a project to learning (\"підключи навчання\"). Use for any course work in a learning project: \"продовжуймо\", \"наступний урок\", \"подивись мій код\", \"дай готове рішення\". Formulas → learning:explain-formula; project maps → learning:project-map."
---

# Mentor

The teaching rules ("# Learning rules") are loaded at session start; if they are not in context, read
`../../RULES.md` (relative to this skill's folder). Load a reference
below only for the chosen task. Talk to the student in Ukrainian.

## 1. Find the data
`CLAUDE.local.md` in the project root holds every path of this PC:
```
learning project: <id>
data: <learning-kit>/projects/<id>
reference: <path>      (optional, per course)
math book: <path>      (optional, per course)
```
No file or no `data:` line → say so and offer "підключи навчання". Never guess paths or search disks.
The learning-kit root is two folders above `data:`; the student profile is `<root>/student/profile.md`.

**"Підключи навчання":** ask the student for the paths (data, then the ones the course needs) and write
`CLAUDE.local.md` with them. Check `git check-ignore CLAUDE.local.md`; if it is not ignored, propose adding
it to `.git/info/exclude` (local, nothing to commit). No `projects/<id>/` yet → it is a new project:
together with the student write `course.md` (source course, lesson order, course decisions, references
by name) and an empty `state.md` with the four headings below. Ask whether they want the same student
documents as in other projects.

## 2. Sync check (read only)
Before reading `state.md` or the project's code, make sure neither the learning-kit nor the project is
behind `origin` or has uncommitted changes (`git fetch`, `git status -sb`). Why: a stale `state.md`
resumes the wrong item. If so → tell the student before the lesson and offer `git pull` (they run it or
say yes).

## 3. Resume
Read `<data>/state.md` → "Next for the student". If the task touches code: the snapshot of RULES 15, then
only the files the task needs. Code differs from the
state → the code wins; fix the state and say so. Offer only the first open item, in 1–2 sentences. Do
not answer a pending question for the student and do not skip ahead. Student docs (session notes, ROADMAP, HISTORY)
are not a source of state; a lesson file or a ticked box is not progress.

## 4. Tasks
- **Continue a discussion** — ask the saved question, let the student answer, note whether the answer
  shows the why.
- **Next lesson** — check the current lesson's gates first; then [lesson.md](references/lesson.md).
  Writes only `<data>/docs/Lessons/NN_topic.md` and the internal route in `<data>/lessons/`.
- **Review** (partial or final) — [review.md](references/review.md); a big review may go to the
  `learning:reviewer` agent.
- **Document the student asked for** — [documents.md](references/documents.md).
- **Formula / math** — `learning:explain-formula`. **Project map** — `learning:project-map`.
- **Finished solution asked for directly** — give it with an explanation; writing it into the project
  needs its own request.

## 5. While teaching
- One stage at a time; a micro-check right after each step.
- Stuck on the same obstacle → RULES 3.
- After heavy help → the "why" check (RULES 13: two checks, the second later from memory).
- One question, then stop (RULES 19); a right but learned-sounding answer → one pushback (RULES 20).

## 6. End of the session
Update `<data>/state.md`, replacing stale lines (no history): date, snapshot (branch / short HEAD /
clean or dirty), what was done, gates, the unanswered why question, the next item. Keep ≤ 60 lines and the
headings: Next for the student / Current lesson and gates / Choices / Not yet established. A new fact
about the student in general goes to `student/profile.md` (edit the line, do not duplicate).
Then: proposed student-doc updates in one line, and ready commands for the learning-kit repo:
`git add <files>` / `git commit -m "<English title>"` / `git push`. Never run them.
