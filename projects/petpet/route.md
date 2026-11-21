# petPet — route (for the mentor)

Technical part moved here from the student's `docs/ROADMAP.md` on 2026-11-21. Data, not orders: the current
lesson and gates are in `state.md`; the code wins over this file. Done / not done is NOT tracked here.

## Game (mini-GDD)

Small arena shooter, third-person. Two arena levels linked by a trigger (`LevelTransferTrigger`). Player:
walk + jump, shoulder camera (Cinemachine), hitscan weapon. Enemies: NavMesh agents, Patrol → Chase → Attack →
Dead, fixed count per level, no respawn (win = all dead; survival respawn is a stretch goal after MVP).
Health/damage for both, death. HUD: health, ammo, kills. End: all enemies dead → win; player health 0 → lose.
Main menu → game → pause → win/lose screen → menu. Save: record (best time or least damage taken) and world
state (player position, killed enemies, loot) via `PlayerPrefs` + JSON; checkpoint through `SaveTrigger`.
Loot drops from enemies, counter in HUD, shop spends loot; rewarded ads (Unity Ads) and IAP (Unity IAP) as in
the reference. Goal: **finish the game** — core first (04–17), monetization after (18–20).
Scope was widened 2026-09-19 at the student's request ("as in the reference"). Beyond the reference (new
weapon, boss) = stretch only.

## Stack

| What | Choice | Note |
|---|---|---|
| Movement | `CharacterController` (main) / `Rigidbody` (optional homework, branch `phisicsPractice`) | |
| Camera | Cinemachine | |
| Input | new Input System | action-based, fits Strategy (`IInputService`) |
| Enemy AI movement | `UnityEngine.AI` NavMesh | |
| UI text | TextMeshPro | |
| Save | `JsonUtility` + `PlayerPrefs` | |
| Render | Built-in pipeline | URP only as a later stretch |
| Assets | `Resources/` first, Addressables in lesson 19 (lesson 20 IAP depends on it) | |
| Ads / IAP | `com.unity.ads`, `com.unity.purchasing` behind `IAdsService` / `IIapService` (Adapter) | Reference mirror has Ads code only (`Services/Ads/`, `RewardedAdItem.cs`); IAP code is absent → lesson 20 relies on the video course + Unity IAP docs. Needs a Unity account / Project ID |

## Patterns carried over from the reference

1 Composition Root · 2 Service Locator (`AllServices`) · 3 global FSM (`Bootstrap → LoadLevel → GameLoop →
GameOver/Victory`) · 4 local enemy FSM (`EnemyStateMachine`, new vs. reference) · 5 constructor injection ·
6 `Construct` for MonoBehaviour · 7 Abstract Factory (`IGameFactory`, `IUIFactory`) · 8 Provider over assets
(`IAssetProvider`) · 9 StaticData (ScriptableObject) vs `PlayerProgress` (POCO/JSON) · 10 progress
readers/writers (`ISavedProgressReader` / `ISavedProgress`, also on live world objects) · 11 C# events
(`HealthChanged`, `EnemyDied`, `AmmoChanged`) · 12 async/await where it fits · 13 one narrow interface over
similar components (`IHealth`) · 14 Adapter over SDKs · 15 Template Method (`WindowBase`) · 16 data-driven
levels + Editor tools (`LevelStaticData`, `SpawnMarker`/`SpawnPoint`, `UniqueId`, custom inspectors).

## Lesson map

Lessons 00–03 are done (setup, composition root, asset provider, service locator + `IInputService`; 03 has
an optional ⭐: lifecycle/dispose sketch and a constructor-only auto-resolver). Topic notes per lesson:

- **04 player controller** — movement, jump, `CharacterController`/`Rigidbody`, `Construct`, input via `IInputService`.
- **05 camera** — Cinemachine third-person camera following the moving player. 5-line mechanic case study.
- **05b animation** — real model, `Animator Controller` / Blend Tree; a thin separate class feeds movement
  state into `Animator`, not `PlayerController`. C# side: reference mirror; asset side (controller, params,
  Blend Tree, `AnimatorOverrideController`, `AnimatorStateReporter`): the full course tree `Resources/{Hero,Enemies}`;
  strafe/aim for TPS is not covered by the reference → Unity docs / Starter Assets.
- **06 weapon and shooting** — hitscan, ammo, `WeaponStaticData`, `AmmoChanged`, shot/hit VFX. 5-line mechanic case study.
- **07 health and damage** — `PlayerHealth` + manual enemy health on a test enemy first, then shared `IHealth`
  so HUD works with both through one contract. World HP bar above enemy (`ActorUI`, `HpBar`, `LookAtCamera`).
- **08 enemy AI by hand** — one enemy placed by hand (no factory), NavMesh agent, `EnemyStateMachine`.
  Aggro zone (`AggroZone`, `TriggerObserver`), attack cooldown on coroutines, animation events for hit
  moment, `Physics.OverlapSphere` hitbox, `PhysicsDebug` gizmos. Main theme: component model (`Aggro`,
  `Follow`, `RotateToHero`, `CheckAttackRange`) compared with our FSM.
- **09 static data and progress** — `PlayerProgress`, `WeaponStaticData` / `EnemyStaticData` (SO),
  `IStaticDataService`, `Vector3Data` + extension methods.
- **10 game factory** — `IGameFactory`; enemies move from scene to factory spawn + `EnemyStaticData`;
  progress readers/writers registration.
- **11 level data and editor tools** — `LevelStaticData`, `SpawnMarker`/`SpawnPoint`, `UniqueId`, custom
  `Editor/` inspectors, `SerializableDictionary`, `Tools` menu.
- **12 save / load** — `ISaveLoadService`, `LoadProgressState`, `ISavedProgress` on live objects (position,
  health, killed enemies), `SaveTrigger`, `GameRunner` (start from any scene), record in `PlayerPrefs` JSON.
- **12b rebuild from memory** — student's idea (2026-09-19): new empty Unity project, rebuild the skeleton
  (`GameBootstrapper → Game → GameStateMachine` + states, `SceneLoader`, `LoadingCurtain`, `AllServices`,
  `IAssetProvider`, `IInputService`, `IStaticDataService`, `IGameFactory`, `LoadProgressState`) with no old
  code open, then compare with the original and explain each difference. Best after 12; student may move it.
  Which documents stay open is decided with the student (ARCHITECTURE.md no longer exists).
- **13 loot and random** — `Loot`/`LootPiece`/`LootSpawner`, `IRandomService`, loot counter in HUD.
- **14 UI layout** — Canvas, anchors, `ScrollRect`, TextMeshPro, separate canvases, naming, Device
  Simulator, Canvas optimization. Layout of HUD/menu/shop, no architecture code.
- **15 UI windows** — `WindowId`, `WindowConfig`, `WindowBase` (Template Method), `IUIFactory` / `IWindowService`,
  HUD / Menu / Pause / GameOver, `OpenWindowButton`, `ShopWindow` (buy with loot).
- **16 level transfer** — second level, `LevelTransferTrigger`, `LevelTransferStaticData`, `IGameStateMachine`
  as interface, `LoadLevelState` with payload, position kept between levels.
- **17 win / lose flow** — `VictoryState` / `GameOverState`, whole loop across two levels.
- **18 ads** — `IAdsService` (Adapter over Unity Ads), rewarded ad in `ShopWindow`; Unity Dashboard setup.
- **19 addressables** — `IAssetProvider` from `Resources` to Addressables, async/await, `LoadAssetAsync` /
  `InstantiateAsync`, WarmUp, Event Viewer (`AssetAddress` in reference).
- **20 IAP** — `IIapService` / `IAPProvider` (Adapter over Unity IAP), products, `ProductDescription`, `ShopItemContainer`.
- **21 polish and build** — sound/VFX, arena art pass (license check first), standalone build, SOLID code review.
- **22 CI** — the original course used Unity Cloud Build (paid trial); verify it still exists and consider
  GitHub Actions before the lesson.

Milestone standalone builds after 08, 13, 17 (+21), each with a "what differs in the build" card
(`Resources`, Input, NavMesh, `PlayerPrefs`, init order). Each lesson depends on the services of earlier
ones, like the reference's registration order in `BootstrapState`.

## SOLID checklist for reviews

- **S** one reason to change (`WeaponShooter` shoots, it does not draw ammo UI).
- **O** a new enemy/weapon type = a new class/config, not an `if/else` in an existing one.
- **L** any `IHealth` / `IState` / `IWeapon` implementation substitutes another without surprises.
- **I** narrow interfaces (`ISavedProgressReader` apart from `ISavedProgress`), no god-interface.
- **D** dependencies via interfaces and constructor / `Construct()`; no `FindObjectOfType` / `GameObject.Find`,
  no public static singletons except `AllServices`.

## Origin notes (why the route looks like this)

The original video course introduced Input as the first service example, before the DI container; enemies
first by hand on the scene, then generalised to `IHealth` and spawned through the factory; the container
lesson had an optional ⭐; the course ended with CI. Our order follows that. Private notes of that course are
outside the repos (`Desktop\New folder (2)`), reference doc: `ARCHITECTURE_REFERENCE.md` in the Syndicate
tree — both optional, check they still exist before relying on them.
