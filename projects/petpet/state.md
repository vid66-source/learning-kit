# petPet — state

Last updated: 2026-11-17. Snapshot: main `c0329b3`, clean (phisicsPractice `139f3e0` last seen 2026-10-23).
No lesson work since 2026-10-11. Check against the code before project work — the code wins.

## Next for the student

The student is back after a break and re-onboarding (the 7 self-check questions below are unanswered; `docs/PROJECT_MAP.md` was
deleted 2026-11-21 as a duplicate of the browser map in `maps/`). Pending, in this order:
Recall quiz in progress (2026-11-21): the student is quizzed topic by topic, then gets a reread list.
Skill `learning:quiz` drafted from this session (plugin/skills/quiz/SKILL.md, uncommitted).
1. Physics quiz over the whole `Kinematics_For_Jump.md`, topic by topic, then one final mixed test (no formula
   named in the task). Plan agreed 2026-11-21: §3.4 → 3.5 → 3.6 → 3.7 → 3.8 → 3.9 → sections 4–7 and the code
   ("Мінімум" steps 1–5), then an extension block §3.10–3.17 (student: "not sure it is needed, but try it to
   consolidate"; skip any step if it feels extra), then the final test. Repeat §3.1, §3.2 from memory.
   Done: §3.1 (own misconception "acceleration decreases" found and fixed by the student), §3.2 derived
   with help, not recalled; units m/s² understood. Reread §3.1, §3.2; second check from memory later.
   §3.3 quiz (2026-11-21): derived t_up = v0/g by themselves; Moon question answered (6x weaker g → 6x longer).
   Gap: sign of g — started from `20 + g·t` (g unsigned in the note, `a = −g` signed); reread §3.1 (lines
   239–266) and §3.3 (491–508) with other numbers. Second check from memory later.
   §3.4 quiz (2026-11-21, in progress): h for (20, 10) and (10, 5) by summing per-second speeds; general
   h = v0²/2g derived with heavy help (split into t_up = v0/g and average v0/2). Gap: average speed over the
   rise from start and top only; "середня = (поч. + кін.)/2" not recalled (§3.2). Open question: v0 ×2 →
   h ×? — answered "×2" (compared v0, not h); asked to compute h for v0 = 20, g = 5. Habit: no brackets in
   a denominator (`v0²/2g`); used 7.5 (an average) in place of v1.
   Habits: expanding brackets / multiplying a fraction (factor goes to the numerator); not flipping the sign
   when moving a term across `=`; (−10)·(−2) computed as −20; writing `v0 = …` for the current speed (`v`);
   answering "так" without showing arithmetic — check on numbers.
2. Then the same quiz for `ServicesResolver` recursion, then the 7 self-check questions of the project map.
3. Then the Rigidbody homework (below). Check the actual branch and code first.
Done: column `y` renamed in tables A and B (§3.2). Student idea: later a random-topic mode over passed topics.

## Current lesson and gates

Lesson 04 (PlayerController). Optional ⭐ homework: the same walk and jump on `Rigidbody` instead of
`CharacterController`, on branch `phisicsPractice` (created from `09de855`, which has `Construct(IInputService)`
wired and no movement). Task text: `docs/Lessons/04_player_controller.md`, section "Опційне ДЗ ⭐".
- Criteria: no tipping over; same speed as the CC version; jump only when grounded; input through
  `Construct` injection; no `AllServices` / `FindObjectOfType` lookup. How to split the movement is the
  student's choice.
- Last seen code: phisicsPractice `139f3e0` (2026-10-23, clean) — `PlayerController` has only `Construct`.
  main `c0329b3` has CharacterController movement and jump.
- Lesson 04 step 6 (a second `IInputService`) was not done as of 2026-09-30; current status unknown.
- Gates (lesson 04 / homework): code — not written · review — none · compile — unknown ·
  Play Mode — not reported · why — not asked.
- Open proposal, no answer yet: fix the homework text that names commit `51130f9` (that commit has no
  `Construct`).

## Choices

- 2026-09-30: optional Rigidbody homework on a separate branch; the CC version stays on main.
- 2026-09-19: unit tests are not part of lessons (own testing course); at review only say where a test fits.
- 2026-09-19: math / vectors / geometry — explain with the math book repo.

Already discussed — do not repeat:
- Unity 3D physics = PhysX. Three levels: (1) components as they are; (2) physics only as queries
  (Raycast / CapsuleCast / ComputePenetration) with own movement on top — the norm for a player character;
  (3) own physics engine — rare (determinism / rollback). Main point: isolate the engine behind own
  abstractions, as `IInputService` does.
- No `IMover` was prescribed; splitting the movement is the student's decision.

## Self-check questions (ask one at a time, no hints; moved here from PROJECT_MAP §7)

1. Why can `GameStateMachine` call `GetService<IInputService>()` in its constructor when another class registers the services?
2. Why does `SceneLoader` take `ICoroutineRunner` and not `GameBootstrapper`?
3. What breaks if `Curtain` is moved out from under `Bootstraper` to the scene root?
4. Why does `Enter<LoadLevelState>()` (no payload) not compile?
5. Why is movement read through `GetDirection()` every frame while the jump arrives as an event?
6. Why does `PlayerController` get its dependency through `Construct`, not a constructor?
7. What exactly changes in the code at lesson 04 step 6, and what does not?

## Pending from old session notes (2026-11-21)

- Lesson 03 optional homework `ServicesResolver` (constructor-only auto-resolver): Play Mode confirmation
  not reported → do not touch PATTERNS / CV_LOG for it until reported. Two remarks left to the student
  (2026-10-04), decisions are theirs: `[0]` instead of the agreed `.Single()`; no check for already registered
  types (an interface parameter → `IndexOutOfRange`). Variant 3 (greedy constructor choice) is in
  `Notes/CSharp/Reflection_Basics.md` §10.
- Rule agreed with the student: a new mechanic in code → a new step in the "Мінімум" section of
  `Notes/Physics_and_Movement/Kinematics_For_Jump.md`; that note is a reference, not a lesson to pass ahead.
- Rigidbody homework tip: air drag = Linear Damping (Kinematics note 3.17).
- Route decisions in force: do not widen the map until lessons 04–06 close (new ideas: one line "later").
  Order 04 → ⭐ Rigidbody → 05 → 05b → 06…

## Not yet established

- No lesson route in `lessons/` yet; no review in `reviews/`.
- Session notes (`docs/SESSION_NOTES.md`) reconciled into this file 2026-11-21; its unique items are under "Pending from old session notes".
- Maps of the code: `maps/README.md` — reading aids, not progress.
