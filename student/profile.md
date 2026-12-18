# Student profile — vid66

The only place for facts about the student. Shared by all learning projects. Update a line in place when
a new fact is confirmed in any project; project progress does not belong here.

## Who

- Field of work: not recorded in the learning files — ask once and write it here.
- Goal: Unity / C# developer job. A CV built from real work (CV_LOG) and interview prep (PATTERNS) —
  be able to explain the architecture of their own code (patterns, SOLID, DI), not only make it run.
- Languages: chat in Ukrainian; reads English docs. Code, commits and identifiers in English.
- Studies unit testing in a separate video course ("Advanced Unit Testing in Unity", since 2026-09-19).

## Level (evidence: prior GitHub projects, petPet lessons 00–04)

- Confident beginner. Knows C# syntax; has shipped several small Unity projects (2D clones, tutorial
  follow-alongs, a solo pre-course TPS attempt `PET-Project` with object pooling, `IDamageAble`,
  config/logic separation). Not a from-zero beginner, not mid-level.
- Strong, demonstrated OOP basics: encapsulation (`private set`, validation via exceptions), inheritance
  (`protected virtual` / `override`), object pooling (twice, independently), Observer, `event` / `Action`.
- Weak: generics and type-system mechanics (`where`, `typeof`, generic methods), named patterns applied on
  purpose, SOLID, Dependency Inversion, Composition Root, manual DI without a container. In their words:
  "патерни, принципи ООП та SOLID я на практиці не сильно розумію". New territory — assume zero exposure
  to these principles, but not to programming in general.
- School math and physics are known but forgotten.

## Known patterns

- **Copies the shape without the understanding.** Evidence: in the old repo `Video_Courses` they had built
  `Dictionary<Type, IPlayerBehavior>` + generic `GetBehavior<T>()` — nearly the same shape as petPet's
  `GameStateMachine`. Re-deriving it in lesson 01 they got stuck on the generics underneath and said
  "майже нічого не розумію з того, що пишу". Working code from them does not prove understanding.
- **Mechanical slip ≠ architecture gap.** Lesson 02 (2026-09-06): three times in a row (`BootstrapState`,
  then `GameLoopState` twice) added a constructor parameter and did not assign it to the field →
  `NullReferenceException`, even after the fix was named. They concluded "я не розумію архітектуру від
  слова зовсім", while every design call that session was right (registered by `IAssetProvider`, not the
  concrete type; reasoned why a private constructor is callable from the static initializer; noticed on
  their own that `GameStateMachine` did not receive `AllServices`).
  Checklist that helped: "for each parameter — will anything after the constructor need it? If yes,
  assign it to a field before writing anything else."
- **Reads literally.** Figurative phrases ("ти прийшов до ідеї") confuse them. Use plain words, define each
  new term before use, one new idea at a time; they skip dense tables of jargon.
- **Formula first does not work.** On the lesson 04 jump math formulas first gave "ніхріна не зрозумів";
  a numeric table and a frame-by-frame trace with their own variable names worked.
- **Wants the why.** Asks for the reason behind each class and choice; a principle shown in their own code
  sticks, an abstract one does not.

## Preferences

- Reads the docs in VS Code Markdown Preview: plain ``` fences, `csharp` tag, no HTML.
- Wants real-code notes for interviews (PATTERNS-style) and an honest skills log with status tags
  (CV_LOG-style). For a new project ask whether they want the same documents; do not assume.
- Commits and pushes code themselves; wants ready commands. Documentation in learning-kit may be committed
  for them on request (2026-12-18); push stays theirs.
- Asked for math, vectors and geometry to be explained with their book repo
  `Basic-Math-for-Game-Development` (2026-09-19).

## Code style (chosen 2026-12-17, RULES 22)

- Names: .NET conventions — PascalCase types, methods, properties, events, constants; `_camelCase` private
  fields, `[SerializeField]` ones too (final choice 2026-12-18: the project already does it; Rider's Unity
  default is without the underscore, so its naming hint is ignored); camelCase parameters and locals; `I` prefix for interfaces; bools as
  questions (`IsGrounded`).
- Member order (option A, "Unity-common", chosen over StyleCop): constants → `[SerializeField]` fields →
  private fields → Unity messages (`Awake`, `Start`, `Update`, `FixedUpdate`, `OnDestroy`, in call order)
  → public methods → private methods.
