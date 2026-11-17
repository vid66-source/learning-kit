# petPet — state

Last updated: 2026-11-17. Snapshot: main `c0329b3`, clean (phisicsPractice `139f3e0` last seen 2026-10-23).
No lesson work since 2026-10-11. Check against the code before project work — the code wins.

## Next for the student

The student is back after a break and re-onboarding (`docs/PROJECT_MAP.md` §7: its 7 self-check questions
are unanswered). Pending, in this order:
1. Question about `docs/Notes/Physics_and_Movement/Kinematics_For_Jump.md` §3.2, tables A and B: rename the
   `y` column header? (`y` is the height at time t, not the distance travelled.) Waits for yes / no; no
   doc edit until yes.
2. The student's answer: in which row of table A is the average speed 0, and why does the body land there
   instead of standing still. Do not give the answer; record whether the explanation shows the why.
3. Then the Rigidbody homework (below). Check the actual branch and code first.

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

## Not yet established

- No lesson route in `lessons/` yet; no review in `reviews/`.
- The session notes file not reconciled with this state (needs the student's permission).
- Maps of the code: `maps/README.md` — reading aids, not progress.
