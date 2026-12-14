---
name: quiz
description: "Recall quiz for a topic the student already studied: finds gaps by asking, one unknown at a time, and ends with a list of sections to reread. Use when the student asks to be quizzed, to refresh, to 'попитай', 'перевір знання', 'повторення', or after a break. Not for new lessons or code review (learning:mentor)."
---

# Recall quiz

Goal: find what the student forgot or never understood, and give a precise reread list (file, section,
line). Not to teach a new topic. Teaching rules: `../../RULES.md`. Talk to the student in Ukrainian.

Built from the first practice session (petPet, kinematics of the jump, 2026-11-21). Every rule below
comes from something that worked or failed there.

## 1. Pick the topic
- The student names it, or take it from the course's lesson list / project map in the data repo
  (`<data>/docs`, `<data>/maps`, `<data>/state.md` "Current lesson"). Only topics already passed.
- Random mode (the student asks "випадкові теми"): take a passed topic not asked recently; keep the last
  asked topics and dates in `state.md` "Not yet established".
- Read the matching note first, so every question has a known right answer. Never show it.

## 2. Question rules
1. **Task in chat, one unknown.** Put the condition and a small table in the message, mark the unknown
   `?`. Numbers first (`v0 = 20`, `g = 10`), letters after. Every follow-up question repeats the data it
   depends on — the original condition (before → after) and what was already found — so the student
   never searches the chat history. Slip seen: "Було: h = 10 … стане h = 20" spread over several messages;
   the student had to ask what the original height was.
2. **Never the formula.** Do not name or write the formula, the result, or the method of the answer —
   not in the question, not in a "note for rereading", not in a hint. The student recalls or derives it.
   Slip seen: writing the formula into a "reread" line spoiled the recall test.
3. **Staircase.** Ask the same unknown for t = 1, then 2, 3, then in general. A general formula comes
   from specific numbers the student already computed. Stuck between numbers and letters → split the
   result into its parts (e.g. time, then average speed), each in letters, each checked on the numeric
   examples already solved; then combine. Slip seen: "now in letters" in one jump kept the student
   writing a per-sample sum for several rounds.
4. **After the staircase, one question of another kind** (not a new computation): apply to a new case
   (the Moon), predict a dependence (v0 doubled → h ×?), find the flaw in a plausible wrong claim,
   connect two topics. Answer first from reasoning, then confirm on numbers. A right answer here is the
   place for RULES 20.
5. **Name moments by value, not by word** ("при `t = 0` і при `t = 2`", not "початок і верх"). Slip seen:
   "початок і верх" was read as start and `t = 1`. Code lines: name them by what they do ("рядок
   швидкості", "рядок зсуву") and repeat the line itself; no ①/② marks. Slip seen: the student called
   the circled marks confusing.
6. **No reading questions** ("which row of the table…"): they test eyes, not memory.
7. **One question, then stop** (RULES 19). No hint next to it, and at most two short lines before it.
   "Так" / "ніби так" to a check is not an answer: ask for the arithmetic written out.
8. **Check on numbers.** A wrong answer: do not correct; ask them to substitute numbers where the right
   answer is known, so they find the contradiction. A new kind of slip → name it as a habit with a
   checklist (RULES 12): e.g. turning an expression into an equation `v0 = …`; moving a factor into a
   denominator.
9. **"Не пам'ятаю" is a valid answer.** Record the section as a gap. Then ask a narrower question built
   from what the student does know, not the answer.
10. **A hint only when asked.** Then a tiny analogous example with other numbers, not the solution. Say
   what it is. After about 3 tries on one obstacle ask once: "ще один приклад чи показати рішення?"
   After a shown solution, re-ask the same idea at once with other numbers; it counts as derived with
   help, not recalled.
11. **A question from the student** about a term, unit or "які формули ми пройшли": answer only what was
   asked, in one or two sentences or a list; then repeat the task unchanged. A narrower question only after
   a wrong answer or "не знаю", never as a bonus to an answer. Slip seen: "так, старі формули" plus "чого
   бракує у t_up = v0/g?" — the student called it an obvious hint.
   A formula list always has a column "коли працює": what each letter means there (`h` = the top point,
   speed 0 there; landing at the start level). Slip seen: a list without conditions; the student used
   `√(2·h/g)` for a point below the top and said the list hid what each formula assumes.
   **Cheat sheet file.** The formula list lives in one student file, `<data>/docs/Notes/Formula_Cheatsheet.md`
   (the student asked for it to stop scrolling the chat; open on the right). One file, sections by topic,
   each with a "Ключові слова" line (Ukrainian, English, Unity API names) for Ctrl+F, a contents list,
   tables in the chat format (§, що шукаємо, формула, коли працює) and one worked example on numbers.
   - In a question neither paste the list nor say where to look (no "шпаргалка, розділ 1–3"): finding
     the formula is part of the test. Slip seen: the student said "не кажи, де дивитись, я маю сам
     орієнтуватись" (2026-11-28).
   - After a topic closes, or right after a solution was shown, add its rows there at once.
   - Only formulas the student already passed; never one from a topic still ahead in the quiz.
   - If the file is missing, create it from the passed topics in `state.md`. Writing it needs the
     student's request (RULES 17); this request stands for the cheat sheet (2026-11-28).
12. Vary the numbers each round; tables: label every column; no `var` in C#; formulas via
    `learning:explain-formula` if a full walkthrough is needed.

## 3. Close each topic
Give the result in four short lists:
- **Знає** — answered from memory or derived correctly.
- **Помилився, виправив сам** — name the misconception and what exposed it.
- **Не згадав** — with file, section, line to reread.
- **Звички** — mechanical slips, not gaps in understanding.

Then write it to `state.md` at once, without asking (the student clears chats; a result only in chat is
lost): topic, date, derived / recalled / gap, habits, what waits for a second check from memory
(RULES 13). Then offer the next topic. Never credit an idea the student did not say.

## 4. A quiz over a whole note
- Agree the topic order and record it in `state.md` first; mark progress there after every topic.
- Mix in an earlier topic now and then without warning, preferring one marked as a gap.
- End with one mixed test: one task per topic plus one that joins several, and the task does not say
  which topic it is from — choosing the method is part of the test.

## 5. What this skill does not do
- Does not edit student documents (RULES 17) and does not commit.
- Does not replace the lesson gates: a quiz result is not a "why explained" gate by itself.
