# learning-kit

Навчальний інструмент: плагін Claude Code `learning` (ментор, профіль студента, пояснення формул, мапа
проєкту) + дані навчання (профіль студента, стан курсів, уроки, мапи, документи студента).
Окремий репозиторій: код навчальних проєктів лишається чистим.

```
.claude-plugin/marketplace.json   маркетплейс "learning-kit" з одним плагіном
plugin/                           плагін "learning" — однаковий для всіх проєктів
  RULES.md                        правила викладання
  skills/                         mentor, learner-profile, explain-formula, project-map
  agents/reviewer.md              незалежне рев'ю (лише читання)
  hooks/hooks.json                SessionStart: правила в контекст кожної сесії
  tools/                          генератор мапи, лінт, тести
student/profile.md                факти про студента — спільні для всіх проєктів
projects/<id>/                    один навчальний проєкт
  course.md  state.md             профіль курсу і поточний стан
  lessons/ reviews/ maps/         маршрути уроків, звіти рев'ю, збережені мапи
  docs/                           документи студента (пише лише студент або на його прохання)
```

Інсталяторів, змінних оточення й правок `settings.json` немає. Є один хук `SessionStart`
(`plugin/hooks/hooks.json`): на старті сесії він лише виводить `RULES.md` у контекст, нічого не блокує й не пише. Плагін копіюється в кеш Claude Code,
тому дані знаходить через `CLAUDE.local.md` у корені проєкту — це єдине місце для шляхів конкретного ПК
(файл не комітиться).

## Підключити до проєкту

У теці проєкту (не тут):

```bash
claude plugin marketplace add F:\claude\learning-kit --scope local
```

```bash
claude plugin install learning@learning-kit --scope local
```

Потім у сесії Claude: «підключи навчання» — ментор спитає шляхи й запише `CLAUDE.local.md`, наприклад:

```
learning project: petpet
data: F:\claude\learning-kit\projects\petpet
reference: I:\UnityProjects\ref_for_claude
math book: I:\UnityProjects\Basic-Math-for-Game-Development
```

`--scope local` — плагін бачать лише сесії в цьому проєкті.
Маркетплейс із локальної теки: `claude plugin list` показує `Read from: …\learning-kit\plugin`, тобто зміни
після `git pull` діють у новій сесії. Якщо ні — `claude plugin update learning@learning-kit`.

## Новий ПК

1. Клонувати `learning-kit` і проєкт.
2. Дві команди `claude plugin` вище (зі шляхом до `learning-kit` на цьому ПК).
3. «Підключи навчання».

На початку сесії ментор робить `git fetch` + `git status` тут і в проєкті та попереджає, якщо копія
відстає або є незакомічене. У кінці — оновлює `state.md` і дає готові команди `git add` / `git commit` /
`git push`. Комітить і пушить лише студент.

## Новий проєкт

1. Дві команди `claude plugin` у теці нового проєкту.
2. «Підключи навчання» з новим `learning project: <id>`.
3. Разом із ментором написати `projects/<id>/course.md` (курс-джерело, порядок уроків, рішення курсу,
   довідники) і порожній `state.md`. Плагін, правила й профіль студента не змінюються.

## Тести

```bash
cd plugin/tools && python -m unittest test_project_map test_project_map_notes test_lint_layer
```

```bash
python -I plugin/tools/lint_layer.py
```

Історія змін — `git log`.
