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

Video additions (2026-12-19): `04/6a 02:48` = course video folder 04, video 6a, time 02:48; "own finding" = from the
course code, not said in the video. Notes: `notes/NN.md` in the local `_Transcripts` folder next to the videos (paid course,
never in git). Supplements for the finished lessons, short, no re-run: 01 — empty start scene 02/4 00:00, second
bootstrapper experiment 02/7 02:07 (infinite loop in the course, petPet may differ), `ChangeState` 02/8a 00:00, coroutine
is not a thread 02/5 04:15; 02 — registration in `Enter` experiment 03/7 00:46; 03 — how to read a class 03/5 01:29,
harm of statics 03/5 02:57, ⭐ `GetState` without a cast 02/8 06:23.

- **04 player controller** — movement, jump, `CharacterController`/`Rigidbody`, `Construct`, input via `IInputService`.
  Video: `Awake` vs `Start` 01/5 05:58 · Script Execution Order 01/5 10:23 · extract on the second consumer 01/4
  07:51
- **05 camera** — Cinemachine third-person camera following the moving player. 5-line mechanic case study.
  Video: `LateUpdate` 01/6 01:03 · camera-relative movement 01/5 05:25
- **05b animation** — real model, `Animator Controller` / Blend Tree; a thin separate class feeds movement
  state into `Animator`, not `PlayerController`. C# side: reference mirror; asset side (controller, params,
  Blend Tree, `AnimatorOverrideController`, `AnimatorStateReporter`): the full course tree `Resources/{Hero,Enemies}`;
  strafe/aim for TPS is not covered by the reference → Unity docs / Starter Assets.
  Video: real body speed into the animator 01/5 09:15 · Any State, Blend Tree 05/1 01:23, 03:37 · do not merge
  hero and enemy animators 05/2 04:21
- **10a (part of 10, added 2026-12-19)** — player spawn moves from `GameLoopState` to `IGameFactory`. Video: 03/2 00:00, 03/3 00:00.
- **12a (part of 09 + 12, added 2026-12-19)** — `PlayerProgress`, `LoadProgressState`, position save. Video: 04/1 01:51, 04/2 00:00,
  04/3 00:43, 04/4 00:42. Earlier than the old order because course health lives in progress from the start (07/1 03:42).
- **06 weapon and shooting** — hitscan, ammo, `WeaponStaticData`, `AmmoChanged`, shot/hit VFX. 5-line mechanic case study.
  Video: weapon stats are data that can change 07/6a 06:16
- **07 health and damage** — `PlayerHealth` + manual enemy health on a test enemy first, then shared `IHealth`
  so HUD works with both through one contract. World HP bar above enemy (`ActorUI`, `HpBar`, `LookAtCamera`).
  Video: `ActorUI` mediator 07/2 00:42 · `IHealth` only after two implementations 07/8 00:00 · death component +
  flag 07/5 03:30, 07/9 04:20 · prefab variants 07/11 00:41
- **08 enemy AI by hand** — one enemy placed by hand (no factory), NavMesh agent, `EnemyStateMachine`.
  Aggro zone (`AggroZone`, `TriggerObserver`), attack cooldown on coroutines, animation events for hit
  moment, `Physics.OverlapSphere` hitbox, `PhysicsDebug` gizmos. Main theme: component model (`Aggro`,
  `Follow`, `RotateToHero`, `CheckAttackRange`) compared with our FSM.
  Video: DECISION 2026-12-19: main = component model as in the course, `EnemyStateMachine` = comparison branch ·
  pros 05/7 01:26, cons 05/15 02:04 · child zone + `TriggerObserver` 05/9 01:29, 05/10 00:00 · coroutine handle
  + flag 05/12 03:33, 05:04 · abstract `Follow` 05/14 00:44 · cooldown after animation end 06/2 02:57 · physics
  query, not trigger 06/3 01:26 · bug hunt: enter/exit swapped 05/11 02:57 (do not reveal) · own finding:
  re-entry during cooldown seems not to stop the coroutine in course code (verify in Play Mode)
- **09 static data and progress** — `PlayerProgress`, `WeaponStaticData` / `EnemyStaticData` (SO),
  `IStaticDataService`, `Vector3Data` + extension methods.
  Video: where numbers live 09/1 01:28–13:32 · field rename 09/4 00:00 · no Unity types in saved data 04/1a
  02:04
- **10 game factory** — `IGameFactory`; enemies move from scene to factory spawn + `EnemyStaticData`;
  progress readers/writers registration.
  Video: `InstantiateRegistered`, `Cleanup` 04/5 05:54, 02:17 · `Construct` replaces event 09/6 07:52 · new
  enemy via data only 09/7 00:00 · spawner first as a scene prototype with tag lookup 08/2 00:00, 08/8 00:41
- **11 level data and editor tools** — `LevelStaticData`, `SpawnMarker`/`SpawnPoint`, `UniqueId`, custom
  `Editor/` inspectors, `SerializableDictionary`, `Tools` menu.
  Video: rework of the lesson 10 prototype 11/1 00:42 · id requirements 08/4 00:00, 08/6 02:06 · `SetDirty` 08/5
  01:26 · marker/point split 11/3 00:40 · `Register` private 11/2 05:41 · Collect button 11/6 00:42
- **12 save / load** — `ISaveLoadService`, `LoadProgressState`, `ISavedProgress` on live objects (position,
  health, killed enemies), `SaveTrigger`, `GameRunner` (start from any scene), record in `PlayerPrefs` JSON.
  Video: save only what reproduces progress 04/Introduction 00:44 · disable `CharacterController` on warp 04/2
  03:36 · registration-order bug 04/6a 02:48 · clear-prefs menu 04/6a 04:57 · own finding: course `AddY` assigns
  instead of adding; duplicate ids in `ClearedSpawners`
- **12b rebuild from memory** — student's idea (2026-09-19): new empty Unity project, rebuild the skeleton
  (`GameBootstrapper → Game → GameStateMachine` + states, `SceneLoader`, `LoadingCurtain`, `AllServices`,
  `IAssetProvider`, `IInputService`, `IStaticDataService`, `IGameFactory`, `LoadProgressState`) with no old
  code open, then compare with the original and explain each difference. Best after 12; student may move it.
  Which documents stay open is decided with the student (ARCHITECTURE.md no longer exists).
- **13 loot and random** — `Loot`/`LootPiece`/`LootSpawner`, `IRandomService`, loot counter in HUD.
  Video: pickup flag 10/4 01:23 · loot range in enemy data 10/3 00:42 · event + refresh in `Start` 10/9 00:43,
  05:39 · HOMEWORK 10/10 01:26–02:58, solution in snapshot 11 = spoiler · own finding: no unsubscribe in
  `LootCounter`, int `Random.Range` excludes the upper bound
- **14 UI layout** — Canvas, anchors, `ScrollRect`, TextMeshPro, separate canvases, naming, Device
  Simulator, Canvas optimization. Layout of HUD/menu/shop, no architecture code.
  Video: Canvas Scaler 12/2 00:43 · 9-slice 12/4 00:43 · nested prefab vs variant 12/4 10:00 · raycast target
  bug 12/9 06:28 · Safe Area 12/12 00:40 · five tips 12/13 00:00 · Device Simulator: check the docs
- **15 UI windows** — `WindowId`, `WindowConfig`, `WindowBase` (Template Method), `IUIFactory` / `IWindowService`,
  HUD / Menu / Pause / GameOver, `OpenWindowButton`, `ShopWindow` (buy with loot).
  Video: no MVC early 13/1 01:22 · inheritance for lifecycle only 13/2 00:41, 05:42 · read/subscribe/cleanup
  13/6 04:15, 13/6a 02:04 · big constructor as a signal 13/5 07:27 · base `Construct` limit 13/7 00:42 · task:
  lay out the money label 13/6 01:21
- **16 level transfer** — second level, `LevelTransferTrigger`, `LevelTransferStaticData`, `IGameStateMachine`
  as interface, `LoadLevelState` with payload, position kept between levels.
  Video: hero position in level data 15/2 00:00 · ⭐ trigger without a container call 15/3 02:50, solution in
  snapshot 16 = spoiler · own finding: loot is not bound to a level in course code
- **17 win / lose flow** — `VictoryState` / `GameOverState`, whole loop across two levels.
- **18 ads** — `IAdsService` (Adapter over Unity Ads), rewarded ad in `ShopWindow`; Unity Dashboard setup.
  Video: test mode 14/2 00:41 · readiness property + event 14/3 09:25 · separate ad item 14/5 00:00 · cast cost
  14/5 13:43 · API outdated, check the docs
- **19 addressables** — `IAssetProvider` from `Resources` to Addressables, async/await, `LoadAssetAsync` /
  `InstantiateAsync`, WarmUp, Event Viewer (`AssetAddress` in reference).
  Video: package in its own commit 15/4 04:19 · reference counting 15/7 01:57–06:07 · verify release 15/9 02:04
  · `InstantiateAsync` skips a frame 15/12 07:07 · coroutine vs async 15/6 03:43 · ⭐ webinar: groups 48:51,
  Analyze 54:36, remote swap 83:08, `Task.WhenAll` 86:56 · own finding: course `Load<T>(string)` starts loading
  twice and leaks one handle · check the docs
- **20 IAP** — `IIapService` / `IAPProvider` (Adapter over Unity IAP), products, `ProductDescription`, `ShopItemContainer`.
  Video: video source now processed (15 videos, no result code) · two layers 16/4 00:00 · codeless 16/3 02:47 ·
  pending purchases 16/6 00:43, 02:53 · limits 16/7 08:33 · own finding: save progress before `Complete` · API
  outdated, check the docs
- **21 polish and build** — sound/VFX, arena art pass (license check first), standalone build, SOLID code review.
- **22 CI** — the original course used Unity Cloud Build (paid trial); verify it still exists and consider
  GitHub Actions before the lesson.
  Video: green master 17/2 00:41 · nightly builds 17/2 07:17 · the course advises CI from project start 17/1
  03:27 → optional simple auto-build after the lesson 08 milestone

Milestone standalone builds after 08, 13, 17 (+21), each with a "what differs in the build" card
(`Resources`, Input, NavMesh, `PlayerPrefs`, init order). Each lesson depends on the services of earlier
ones, like the reference's registration order in `BootstrapState`.

## Comparing architectures (student's decision, 2026-12-19)

Main follows Syndicate. At a real architecture choice: commit the core part, then two neutral branches
`fork/NN-topic-a` / `fork/NN-topic-b` with the same behaviour and different structure; never hint which is better or where
it comes from. The student compares, chooses and argues; then the review. The branches are never merged.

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
