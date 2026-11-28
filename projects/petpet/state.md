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
   §3.4 quiz (2026-11-21, done): h for (20, 10) and (10, 5) by summing per-second speeds; general
   h = v0²/2g derived with heavy help (split into t_up = v0/g and average v0/2). Gap: average speed over the
   rise from start and top only; "середня = (поч. + кін.)/2" not recalled (§3.2); asked if it always holds
   (told: only with constant acceleration). Self-fixed: wrote average as (v0 − v)/2, found `+` on the
   t = 0..1 example (10 and 5 → 7.5). Dependence v0 ×k → h ×k²: first answered ×2, then "не знаю"; found
   time ×k and average ×k each, but not why they multiply (said "3 в квадраті" / "чомусь перемножа") —
   solution shown (10 → 30 → 90, rectangle 5×2 → 15×6); re-asked with v0 ×4 → answered ×16 step by step.
   Derived with help, not recalled. Second check from memory later: why ×4 / ×9, not ×2 / ×6. Reread §3.4
   (lines 510–537), §3.2 (268–489).
   §3.4 habits: compared v0 instead of h; difference read as ratio ("між 2 і 4 — 2, отже в 2 рази");
   counted samples as seconds (5 readings at t = 0..4 → "5 с"; fence posts); dropped the t = 0 speed from
   a per-second average; took v0 = 20 for a v0 = 30 task; no brackets in a denominator (`v0²/2g`);
   used 7.5 (an average) in place of v1.
   §3.5 quiz (2026-11-22, done): first "не знаю"; found v0 by guess-and-check (v0 = 10 → h = 5), then by
   ratio (h ×9 → v0 ×3, "корінь з 9"). Self-fixed: h ×4 → v0 ×4, checked v0 = 40 → 80 m (×16). Asked to
   see the §3.4 derivation again (shown: time, average, product, fraction multiply). Then derived
   v0 = √(2·g·h) by themselves (×2g both sides, root), checked h = 45 → √900 = 30. Designer question
   (h ×2 → v0 ×2?): first "приблизно", then found v0 = 20 gives 40 m (×4); answered ×√2 (with "?").
   Student remark: the trap question was too obvious — make pushbacks subtler. Second check from memory
   later: v0 from h, and h ×2 → v0 ×√2. Reread §3.5 (lines 539–571), §3.4 (510–537).
   After: "не розумію принцип ×√2" — explained (v0 acts twice: average and time; √2 = number that times
   itself gives 2; square 1×1 → 1.41×1.41). Re-asked h ×3: answered √3 but said "time ×3, speed ×3";
   fixed on the table (×3·×3 = 9) → average ×√3, time ×√3. Explained with help, not recalled.
   §3.6 quiz (2026-11-22, done): t_up for h = √(2·g·h)/g by themselves (h = 20 → 2 s); not simplified to
   √(2·h/g) at first; after closing, simplified it themselves by squaring (got 2h/g, check 4 ≠ 2 → root:
   √(2·h/g)). Habit: squared an expression, not both sides of `t = …` (note lines 575–580). Thought the fall starts at 10 m/s (fixed: v = 0 at top).
   Hypothesis "fall time differs from rise time" checked on v0 = 20 and 40 → equal; asked "always?" —
   told: yes without air drag and landing at start level (§3.7). Air time t = 2·(v0/g) derived with a
   narrowing hint ("середня тут не потрібна"), checked 8 s. Platform 15 m: "менше, бо відстань менша",
   then fall 20 → 15 m = 5 m → 1 s by themselves (total 3 s). Student question: why 10 m in the first
   second from rest — answered 5 m (average 5); they extended it themselves (from 10 m/s → 15 m).
   Second check later: t = 2·v0/g and when it fails. Reread §3.6 (573–609).
   §3.6 habits: per-second speed `v2 = v1 + g·t2` (previous speed plus full time, counted twice);
   took a sum for the result before dividing (`… / 5 = 100`); "дає 8" without arithmetic.
   §3.7 quiz (2026-11-23, done): fall from H = 45, v0 = 0. Said "не вистачає часу", then "не бачив рівняння
   на час" — did not reuse t_up = √(2·h/g) for a fall until asked the rise of 45 m (narrowing question).
   Time 3 s, speed v = 0 + 10·3 = 30 (sign kept). Own expression v = v0 − g·√(2h/g) checked → −30; explained
   minus = moving down. Rise/fall symmetry explained in own words (same 10 m/s per second taken, then
   given back); wrote "прискорення вгору", fixed when asked: down at t = 1 and t = 4. Not asked: one-root
   form √(2·g·H). Second check later: fall time and impact speed from H, and why impact speed = jump v0.
   Reread §3.7 (611–643), §3.6 (573–609).
   §3.7 habits: answered another unknown (speed expression when time was asked); "30" for time with no
   arithmetic.
   §3.8 quiz (2026-11-23, in progress, paused on frustration "нащо воно мені треба"): h = 1.5, t_up = 0.5
   → derived v0 = 2h/t (= 6) and g = v0/t (= 12) by themselves (algebra via h = g·t²/2, g = 2h/t²).
   Self-fixed: `v0 − (v0 − g·t)` expanded as `v0² − v0·g·t`, fixed after computing the inner bracket.
   Gaps: average written (v0 − v)/2 again (as in §3.4; found `+` on 10 and 10); "0 не можна ділити на
   число" (told: 0/2 = 0, only division by 0 is forbidden); forgot dividing by a fraction (told: multiply
   by the flipped one); first said weaker g for a faster rise (fixed via Moon and 6/12 vs 6/6 → 1 / 0.5 s);
   t_up ÷2 → g ×? answered √2, computed 48 (×4) but could not say why — solution shown (time acts twice:
   v0 ×2 and that speed removed in half the time). Resumed same day: re-ask t_up 0.5 → 1 s, h = 1.5 →
   v0 = 3, g = 3 computed alone. Guessed "g компенсує шлях вгору і вниз" (no fall in g = v0/t_up); step
   tables filled (speed ÷2 → 6, time ×2 → 3) but still "не знаю" for one-sentence why ÷4 — closed there
   (done, why not explained). Second check later from memory: v0 and g from h and t_up; t_up ×k → g ÷k²
   and why. Reread §3.8 (645–674).
   §3.8 habits: average with `−`; 12/(1/4) computed as 32.
   §3.9 quiz (2026-11-23, done, numbers only): v0 = 10, edge at 3.75 m. Read the task as "jumps off the edge"
   → 0. Used h = (v0/2)·t → t = 0.75, refuted it themselves (height 4.69). Then √(2h/g) for a mid point —
   student objected the formula list showed no conditions (fair: list now has "коли працює"). Top 5 m found
   alone; with narrowing: fall 1.25 m from top → −5 by themselves; +5 going up via §3.7 symmetry, doubted
   it ("не вірю") and verified (t = 0.5, 15/4 = 3.75). Edge at 6 m: "не дострибне" (top 5) alone.
   General formula of §3.9 not derived (not asked). Second check later: speed at a mid height, why ± and
   when no answer. Reread §3.9 (683–724).
   §3.9 habits: `5 = 10 + 10·t` (sign of g again) and then dropped the minus of −0.5; formula written
   without numbers twice.
   Code quiz (2026-11-23..25, "Мінімум" steps 1–3, 5; §6.1, §7): Jump() with h = 1.25, gravity −10 → 5 alone;
   `2` instead of `-2` → √(−25) "не може бути" (told: Mathf.Sqrt gives NaN, breaks silently). Frame 1
   (dt 0.1): speed 5 + (−10·0.1) = 4 after a sign slip; offset 0.4. Thought moveOffset is unused (told:
   goes to Move in Update). Swapped lines: offset 0.5, speed 4 (first "−4.99"); claimed speed must differ
   with a different offset — found the speed line has no offset in it. Sums: code 1.0, swapped 1.5;
   why — with narrowing: real frame distance = average 4.5 · 0.1 = 0.45, code takes end speed → 0.05 short
   per frame, 5 frames → 1.25 − 0.25 = 1.0. Guessed 20 FPS "deviation ×2"; computed 0.0125 per frame,
   10 frames → 0.125 → "недобір вдвічі менший" (guess refuted on numbers). Asked to re-explain shortfall /
   overshoot / height (explained). Student remark: ①/② marks confusing (skill rule 5 updated); asked
   whether reasoning-first is adequate (told: a guess is a hypothesis, numbers decide). Ground reset:
   without it 100 frames → −100 alone; first fall frame −101 / −3 → 10.1 / 0.3 m; "моментальне
   приземлення" alone. Not asked: §4 units, §5 why ·dt keeps distance per second equal at 30/60 FPS.
   Second check later: why code peak < h, and the FPS effect; why the −2 reset. Reread "Мінімум"
   (10–93), §7 (1253–1286), §5 (1161–1205).
   §3.10 quiz (2026-11-25, done, by the route top + fall, not the note's one-line formula): platform 3.75 m,
   v0 = 10 → own plan (top 5, rise 1 s, fall 1.25 m), then started per-0.1 s sums — told the fall-from-rest
   time is the 3.6 row; √(2·1.25/10) first written as 1.25/10 (dropped 2 and root), fixed step by step →
   0.5, total 1.5. Cliff −15 m: top 5, fall 20 m → 2 s, total 3 s alone. Student remark: `v = v0 − g·t`
   "wrong, must be +" — told both are right (g unsigned vs signed a = Physics.gravity.y), mixing is the
   error. Second check later: landing time on a platform / below the start. Reread §3.10 (728–773).
   §3.11 quiz (2026-11-25, done): gap jump s = 6, v0 = 10 → t = 2, D = 12 alone. Designer: s ×2 → ×2 by
   reasoning alone; h ×2 → first "вдвічі" (assumed v0 ×2, time 4); fixed v0 = √200 = 14.14, t = 2.83,
   D = 16.97 → ×1.41 (first read it as 2.8, then said misread). Could not link 1.41 to §3.5 √2 — solution
   shown (chain h → v0 ×√2 → t ×√2 → D ×√2); re-ask h ×4 → "√4 = 2" right. Derived with help, not
   recalled. Second check later: D from s and h; why h ×2 gives only ×1.41. Reread §3.11 (775–814), §3.5.
   §3.12 quiz (2026-11-25..26, done): s = 5, h = 1.25, D = 5 → t_up = 0.5 (D/s halved) by themselves,
   then √(2h/g) squared → 0.25 = 2.5/g; solved as g = 0.25·2.5 and then 6.25 — fixed on `6/g = 2` → 3
   (own method ×g, ÷2); asked how to divide decimals in the head (told: ×100 both, or 0.25 = 1/4) → g = 10;
   v0 = √(2·10·1.25) = 5 alone. D ×2: asked "час той самий?"; used whole air time 2 s as t_up (g = 0.625),
   fixed → t_up = 1, g = 2.5. Link D ×2 → g ÷4 (= §3.8) stated by me, not by the student. Second check
   later: g and v0 from h, D, s; solving `a = b / g`. Reread §3.12 (816–860).
   §3.12 habits: `a = b / g` solved as g = a·b; air time used as rise time.
   §3.13 quiz (2026-11-26, done, alone): v0 = 10, g_up 10, g_down 40 → top 5, t_up 1, t_down
   √(2·5/40) = 0.5 (total 1.5 implied). Tester claim "g_down 40 made the jump lower" refuted in own words:
   the height is reached under g_up before the fall starts. Not asked: landing speed. Second check later.
   Reread §3.13 (862–890).
   §3.14 quiz (2026-11-26, done, with check-questions): v0 = 10, g = 10, release t 0.5, ×0.5 →
   y 3.75, v 5 → 2.5, extra 0.3125, top 4.0625; release t 0.75 → 4.6875 + 0.078125 = 4.765625.
   Slips found by contradiction: multiplier forgotten (top = 5 = held jump); 3.75 + 1.25 written 6.25;
   in h2 used speed before ×0.5 as start. Prediction "later release → higher?" undecided (two opposite
   arguments); after numbers: "longer stretch at the high (uncut) speed". First argument said "speed
   was accelerating while held" — wrong idea, not corrected aloud yet; second check later.
   Quiz-wording slip: "множить швидкість на 0.5" read as per-frame acceleration / ×1.5 → state once,
   when, and after that only gravity. Reread §3.14 (892–933).
   Code habits: multiplication as addition (1·0.4 → 1.4, 1·0.6 → 1.6, 4.5·0.05 → 4.55); sign of
   gravity dropped (5 + 10·0.1); halving 9.5 → 4.25; speed given where an offset was asked.
   §3.5 habits: multiplied a fraction's denominator too (`2·(v0²/(2g))` → `/2(2g)`; fixed on 2·(6/3));
   no brackets under a root (`√2gh`); rounded mid-calculation (t ≈ 2.83 → 3); left arithmetic unfinished
   (wrote the expression, not the result); wrote "100 = 200" with no arithmetic.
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

- 2026-11-23: physics quiz format kept as is (derivations stay) after the student asked "навіщо розуміти
  формули, можна шукати в інтернеті"; offered "pick and apply, cheat sheet allowed", student chose to keep
  the current format. A formula list on request stays allowed.
- 2026-11-23: student asked for the formula list (with "коли працює") in every question message; only
  formulas already derived, never the one the question is about.
- 2026-11-28: the formula list moves to one cheat sheet file `docs/Notes/Formula_Cheatsheet.md` (student
  asked: "шпаргалка, яка буде поповнюватись", opened on the right instead of scrolling the chat). One file
  for all topics, sections + "Ключові слова" for Ctrl+F (recommended over several files; split later if it
  grows). Standing request to keep it updated after each topic. Questions point to its sections.
- 2026-11-28: student asked "навіщо вчити математику, є ж рушії/API"; answer: a working minimum, the rest
  when a task needs it. Student chose to finish the quiz.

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
