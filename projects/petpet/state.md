# petPet — state

Last updated: 2026-12-18. Snapshot: phisicsPractice, walking on Rigidbody (last seen before its commit, base `139f3e0`); main `c0329b3`.
Rigidbody homework started 2026-12-17. Check against the code before project work — the code wins.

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
   §3.15 quiz (2026-11-28, done, derived with help): 90° → h 5, 0° → no jump (alone). sin/cos and
   Dot not recalled → solution shown, full trig road taught on request (ramp, triangles, sum formula).
   After that alone: ramp 8 m at 30° → 4 m; 60° → vertical 10·0.866 = 8.66, h = 8.66²/20 = 3.75.
   Pushback "put full 10 → h 5": rejected, but reason vague ("vector at 60°"). Misconception: speed at
   the top = 0 → found by splitting into parts: horizontal 10·cos 60° = 5 the whole flight, so at the
   top speed is 5 sideways; the height formula needs speed that drops to 0 — only the vertical part.
   Wording slip: "сила вбік" for speed. Second check later: why the full speed does not go into h;
   75° via the sum formula (not asked). Reread §3.15 (935–979).
   §3.16 quiz (2026-11-28, done; formula alone, code fix derived with help): one frame v 6, g 10, dt 0.1
   → 0.55 via average speed (alone); v 3, dt 0.2 → 0.4 via v·dt − g·dt²/2 (after asking how else;
   distributive expansion shown on request). PC order on same frame → 0.2. "Why less": first "dt
   multiplied twice, a bug" (wrong; exact also has dt²) → via offset ÷ dt found 2 = average, 1 = end
   speed. Code fix: first wrote the average into `_velocity.y` → found on numbers that speed then drops
   by 1 per frame instead of 2 (gravity halved). After a price example: saved startY before the speed
   line (alone) but `float + Vector3`; then a y-only vector dropped x; then tried `_velocity.x · sin/cos`
   → found on numbers that `|v|·cos` = `_velocity.x`. Solution shown (copy `_velocity`, replace y with
   average; Vector3 is a struct copy). Re-asked at once: (2, 5, 1), dt 0.1 → (0.2, 0.45, 0.1) alone.
   Slips: wrong value in place of a name (3 for gravity, dt 0.1 for 0.2); `Vector3.Zero` twice; 4·0.2 = 2;
   number vs code mixed ("? = 4·0.2"); "3 after the frame" for an assigned variable. Second check later:
   why PC undershoots (end speed vs average), and writing the exact step without help. Reread §3.16
   (980–1038).
   §3.17 quiz (2026-11-28, done): g 10, k 0.25 → drag at v 20 = 5, a = 5 (first 15: computed speed
   20 − 5, not acceleration); v 40 → a 0 (first wrote k·v − g, swapped order, found on v = 20 row);
   then alone: speed stays 40 (gravity adds, drag takes equally); thrown at 60 → a −5 (wrote unit m/s),
   brakes to 40; k 0.5 → 20; first wrote the condition g − v·k = 0, then v_term = g / k. Misconceptions
   on the way: "start speed is 10" (g taken for speed), "drag takes a fixed 0.25" — explained on
   request. Jump up with drag: "lower than 5" right, reason vague ("extra force"); wrote
   a = −(g·t + v·k) → found no t in the data; then a = g + v·k (sign lost), numbers −12.5 / −11 right.
   Why the formula fails (a not constant, |a| > g on the way up) — stated by me, counts as explained
   with help. CC clipping: Max(−25, −20) = −20, Max(5, −20) = 5 (wrote −5, called it inattention);
   Min instead of Max → always −20 (alone). Not asked: v(t) with e^(−k·t) (only checked in the note).
   Second check later: why h = v0²/(2g) fails with drag. Reread §3.17 (1039–1146).
   Final mixed test (2026-11-28, done, 8 tasks, cheat sheet allowed, student says when used):
   1 y(t=2) v0 12 g 8 → 8 (formula from sheet; puzzled that y(1) = y(2) → explained: past the top at 1.5);
   2 platform 3.2 → v0 8 (sheet; moved 2g as a divisor: v0² = 3.2/20, found on v0 10 / h 5);
   3 gap run 6, up 10 → 12 m (t_up from sheet); 4 g 10/40, v0 20 → 3 s (sheet); 5 release t 1 ×0.5,
   v0 20 → 16.25 (sheet; y1 first 5 for 20 − 5); 6 angle 20 at 30° → 5 m (alone, sheet not mentioned);
   7 frame v 8 dt 0.2 → exact 1.4, code 1.2, gap 0.2 (dropped the square, 8·0.2 = 0.16, 8 − 2 = 3,
   took v·dt = 1.6 as exact; each found on a solved frame or the sign; looked tired);
   8 fall 45 m, cap 20 → 3.25 s (alone, joined fall + clipping). All right in the end; method choice
   right in every task. Formulas mostly looked up, not recalled → recall of §3.3–3.6 formulas waits
   for the §3.1/§3.2 recall round. §3.1/§3.2 recall from memory: skipped by the student's choice
   (2026-11-28, "нащо без шпаргалки?" → options given, chose skip). Quiz over Kinematics_For_Jump.md
   FINISHED; §3.1, §3.2 stay "waiting for a second check from memory".
   Code habits: multiplication as addition (1·0.4 → 1.4, 1·0.6 → 1.6, 4.5·0.05 → 4.55); sign of
   gravity dropped (5 + 10·0.1); halving 9.5 → 4.25; speed given where an offset was asked.
   §3.5 habits: multiplied a fraction's denominator too (`2·(v0²/(2g))` → `/2(2g)`; fixed on 2·(6/3));
   no brackets under a root (`√2gh`); rounded mid-calculation (t ≈ 2.83 → 3); left arithmetic unfinished
   (wrote the expression, not the result); wrote "100 = 200" with no arithmetic.
   Habits: expanding brackets / multiplying a fraction (factor goes to the numerator); not flipping the sign
   when moving a term across `=`; (−10)·(−2) computed as −20; writing `v0 = …` for the current speed (`v`);
   answering "так" without showing arithmetic — check on numbers.
2. 7 self-check questions: DONE 2026-12-06 (results under "Self-check questions").
   `ServicesResolver` recursion quiz (2026-12-07 .. 2026-12-14, DONE): student answered by tracing the code.
   - Countdown(Clock): 2026-12-07 predicted "Countdown created" first (wrong); misconceptions
     `GetParameters()` of a parameterless ctor = null, `new object[0]` = 1 element (ran: False / 0 / 0).
     2026-12-14: order right alone; did not understand "return of the nested call" (asked what nested /
     outer means — explained with a call tree); misconception: Clock ctor runs again inside Countdown
     (self-fixed on "how many times is 'Clock created' printed"). ~3 tries → solution shown (step table:
     each call has its own variables; return value replaces the call expression → outer `arguments[0]`).
     Re-asked on Lamp(Light): "object of type Light" alone; pushback "typeof(Light)?" defended alone.
   - 3-level chain Forest → Tree → Seed: order and `arguments` of all 3 calls right alone. Asked why an
     empty array gives no NullReferenceException — explained (empty array vs null).
   - Interface parameter (real `SceneLoader(ICoroutineRunner)`): first said "fails at Invoke"; did not know
     interfaces have no ctors (ran: ISound 0, abstract Animal 0 — implicit ctor is protected, Stone 1,
     `[0]` → IndexOutOfRangeException). Then said "outer call", self-fixed on counting SceneLoader ctors →
     inner call, `GetConstructors()[0]`, IndexOutOfRangeException alone.
   - `[0]` vs `.Single()` (Alarm with 2 ctors): both predicted right (ran: [0] = .ctor(), Single →
     InvalidOperationException). Told: GetConstructors order is not guaranteed. Choice wavered, then
     `.Single()`; reason found alone: `[0]` fails later and elsewhere (missing Clock), Single fails at once.
   - Cycle Chicken(Egg) / Egg(Chicken): "infinite loop" → traced 2 calls, no Invoke reached, console empty;
     ends with "переповнення пам'яті" alone (ran: "Stack overflow.", depth > 5000, not caught by catch).
   Habits: answers part of a multi-part question; imprecise names ("call of the interface constructor").
   Reread: `docs/Notes/CSharp/Reflection_Basics.md` §4 "Рекурсивне resolve параметрів" (~526–601).
   Second check from memory later: where the inner return value goes and why the outer call continues on
   the same line; why an interface parameter breaks the resolver; why `.Single()` over `[0]`.
3. Rigidbody homework STARTED 2026-12-17 (stage 1 of 3 given: Rigidbody instead of CC on Player, stands,
   does not tip; then stage 2 walk at CC speed, stage 3 jump only when grounded). Stage 1 DONE in Play Mode
   (student, 2026-12-17, uncommitted prefab/scene): fixed own oversized BoxCollider on Plane (back to
   MeshCollider), removed Rigidbody from Plane; misconception Freeze Rotation Y = "keep Y axis upright" →
   found X (fall forward) and Z (fall sideways) via the skewer picture. Why-check passed (first check).
   Stage 2 code done: velocity x/z set, y kept; y = 0 bug fixed by the
   student alone; walks, stops, falls (student, 2026-12-18), 12 m in 2 s not confirmed. Stage 3 (jump) given
   2026-12-18, not written; advised velocity.y = sqrt(2gh), Impulse = m * v explained with numbers.
   Jump split in 3 small steps (student was lost): 1 subscribe to OnJumpPressed and log, unsubscribe on
   destroy; 2 leave the ground; 3 only when grounded. Now at step 1; _jumpHeight = 6 must become 1.5.
   Style left: unused using, `var` for convertedDir. Kinematics note was
   renumbered 2026-12-17: the old section numbers in this file map old 3.1-3.8 -> 2.6-2.13, 3.9 -> 3.6,
   3.10 -> 3.7, 3.13 -> 3.8, 3.14 -> 3.9, 3.15 -> 3.13, 3.16 -> 3.5 (and 7 -> 2.18), 3.17 -> 3.10.
   Open question asked:
   what breaks if `InputService` inherited MonoBehaviour with the same `RegisterService` line (unanswered).
   Lesson 04 step 6 (second IInputService) NOT done in code on any branch (checked 2026-12-17).
Done: column `y` renamed in tables A and B (§3.2). Student idea: later a random-topic mode over passed topics.

## Current lesson and gates

Lesson 04 (PlayerController). Optional ⭐ homework: the same walk and jump on `Rigidbody` instead of
`CharacterController`, on branch `phisicsPractice` (created from `09de855`, which has `Construct(IInputService)`
wired and no movement). Task text: `docs/Lessons/04_player_controller.md`, section "Опційне ДЗ ⭐".
- Criteria: no tipping over; same speed as the CC version; jump only when grounded; input through
  `Construct` injection; no `AllServices` / `FindObjectOfType` lookup. How to split the movement is the
  student's choice.
- Last seen code: phisicsPractice `139f3e0` + uncommitted Rigidbody walking (2026-12-18).
  main `c0329b3` has CharacterController movement and jump.
- Lesson 04 step 6 (a second `IInputService`): not done on any branch (2026-12-17).
- Gates lesson 04 (main `c0329b3`): code — yes except step 6 · review — 2026-12-17 by me, no findings ·
  compile — implied by Play Mode · Play Mode — works (student, 2026-12-17) · why — not asked.
- Gates homework: code — stand and walk written, jump not · review — partial, 2026-12-18 · compile — implied by
  Play Mode · Play Mode — walks, stops, falls (student, 2026-12-18) · why — stage 1 first check passed.
- Open proposal, no answer yet: fix the homework text that names commit `51130f9` (that commit has no
  `Construct`).

## Choices

- 2026-12-18: focus on architecture and finishing the project; physics / math only as a working minimum.
- 2026-12-18: idea for later, Blender basics (pivot, FBX export), fits lesson 05b; not before 04-06 close.

- 2026-12-17: student worried about AI writing code fast; offered alternating "write / review AI version
  with a hidden bug" for the homework — student chose to write everything alone for now ("основи").

- 2026-11-23: physics quiz format kept as is (derivations stay) after the student asked "навіщо розуміти
  формули, можна шукати в інтернеті"; offered "pick and apply, cheat sheet allowed", student chose to keep
  the current format. A formula list on request stays allowed.
- 2026-11-23: student asked for the formula list (with "коли працює") in every question message; only
  formulas already derived, never the one the question is about.
- 2026-11-28: the formula list moves to one cheat sheet file `docs/Notes/Formula_Cheatsheet.md` (student
  asked: "шпаргалка, яка буде поповнюватись", opened on the right instead of scrolling the chat). One file
  for all topics, sections + "Ключові слова" for Ctrl+F (recommended over several files; split later if it
  grows). Standing request to keep it updated after each topic.
- 2026-11-28 (later): questions do NOT name the cheat sheet or its sections ("не кажи, де дивитись, я
  маю сам орієнтуватись"); finding the right formula is the student's job.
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

Quiz started 2026-11-28 (student asked "7 питань самоперевірки"; ServicesResolver quiz skipped by that request).
- Q1 (done, with narrowing): chain Bootstrapper → Game → GSM described alone; "не знаю" which line triggers
  registration; misconception: BootstrapState code runs on `Enter<BootstrapState>()` (constructor vs Enter
  mixed). After narrowing: registration in the constructor, runs at `new BootstrapState(...)`, above
  GetService — alone. Lines swapped → "no keys" right; predicted Dictionary missing key → `null` (ran:
  KeyNotFoundException); then named the exception with key IAssetProvider. Line not named (AllServices
  GetService, called from the GSM constructor). Second check later: constructor runs at `new`, not at Enter.
- Q2 (done, with narrowing): first "потрібна функція" (vague); misconception: a parameter of the concrete
  type "loads more" into memory → isolated ReferenceEquals example, predicted one object (ran: True). Then
  alone: another runner → concrete param must change, interface param unchanged. Not said: SceneLoader would
  see all of GameBootstrapper. Second check later: why an interface parameter, not the class.
- Q3 (done, with narrowing): first "breaks at Enter/Show" (Show still runs in Bootstrap scene); then alone:
  Curtain at root dies with the old scene, child survives with Bootstraper; line `Exit → Hide`; then the
  full chain alone (BootstrapState → Enter<LoadLevelState,string> → Enter → Load coroutine → isDone →
  onLoaded → Enter<GameLoopState> → Exit). Many narrow steps on one chain annoyed the student — ask a
  chain in fewer, bigger steps. Second check later: what breaks and when.
- Q4 (done): LoadLevelState implements IPayloadedState, not IState — alone (constraint named by me).
  Hypothetical "add IState + empty Enter()": compiles — alone; overload example predicted "end" right.
  Student asked: name every hypothetical change explicitly ("уявимо, що в X додали метод Y").
  Second check later: what the `IState` constraint protects from.
- Q5 (done): held state polled vs one-time event — alone. Pushback "read jump via IsJumpHeld()": first
  unsure; on numbers 60 FPS × 0.5 s = 30 frames alone, then "стрибне ще раз" alone.
- Q6 (done, solution shown): "не знаю"; found no `new PlayerController` and the Instantiate → GetComponent →
  Construct sequence; solution shown (Unity creates MonoBehaviours, parameterless constructor, `new` on a
  MonoBehaviour not allowed; method injection; cost: object exists without the service until Construct).
  Re-asked: explained in own words (our `new` vs Unity API without parameters). Slip: "плеєр тримає
  сервіс" (GameLoopState holds it). Derived with help, not recalled. Second check later from memory.
- Q7 (done, with narrowing): first: edit InputActions + a gamepad service (missed "walks in a circle by
  itself", no device); then put a second GetService in GSM and found alone that one key gives one object;
  predicted Dictionary.Add with the same key "replaces" (ran: ArgumentException); then the one-line change
  in BootstrapState.RegisterServices (`<IInputService, CircleInputService>`) alone; "all other files
  unchanged, even the prefab" alone. Why it matters for PlayerController (depends only on IInputService)
  stated by me. Second check later: where the implementation is chosen (composition root).
- Quiz FINISHED 2026-12-06. Reread: Q1 → Lessons/02 lines 120–140; Q2 → Lessons/01 148–170, 218;
  Q3 → Lessons/01 206, 260; Q4 → Lessons/01 88–134; Q6 → Lessons/04 12–35; Q7 → Lessons/04 195–255.
  Habit: Dictionary behaviour guessed from intuition (missing key → null, same key → replace) — check by
  running. All 7 wait for a second check from memory (RULES 13).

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
