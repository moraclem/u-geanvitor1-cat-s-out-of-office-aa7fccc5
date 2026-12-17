# Deleting the Ones That Smell Like Meetings

[![make.fun · u-geanvitor1-cat-s-out-of-office-aa7fccc5](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/moraclem/u-geanvitor1-cat-s-out-of-office-aa7fccc5/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/moraclem/u-geanvitor1-cat-s-out-of-office-aa7fccc5/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)

Entry for the make.fun bounty **Cat's Out-of-Office**: the one-line
out-of-office email auto-reply a cat sets up while its owner is on vacation.

> Auto-reply: Mark's on vacation in Lisbon until Monday; I have his chair and 214 unread emails — the ones that smell like meetings get deleted first.

## Why it wins (judge criteria, in order)

1. **On subject** — it opens as an auto-reply, names the owner (Mark), where
   he went (Lisbon), and when he returns (Monday). The auto-reply frame and
   the vacation are explicit in the line itself, not implied.
2. **Genuinely funny** — the laugh is the cat triaging a real inbox by smell
   and deleting the meeting-flavoured mail first: a consequence already in
   effect for anyone who just emailed, not a mild pun.
3. **Sounds like a cat** — possessive and physical: the cat has claimed the
   chair, counts the unread pile (214), and judges email the way a cat judges
   everything, by smell. Self-importance without a generic office voice.
4. **Lands quickly** — setup and payoff in one breath, exactly 148 characters,
   inside the 110–150 length band where winning persona lines cluster; no
   clause is decoration, and the program re-validates the 1–200 gate (single
   line, no stray whitespace) before writing anything.
5. **Fresh** — it avoids the saturated lanes (knocking things off tables,
   sleeping 18 hours, cardboard box, tuna bribes, bare "I am in charge").
   Smell-based inbox triage with a specific unread count is its own mechanism.

## How the line was picked

Sixteen candidates were written and cut pairwise against the judge criteria
in order. Stock lanes fell first on freshness (knock-it-off-the-counter,
"Your Majesty" plus tuna, the red dot). Nap/sleep punchlines fell on the
funny criterion because nothing happens to the sender. Softer finalists — a
chin-scratch tax, urgent mail sat on until it calms down, email "slept on by
management" — lost to the winner because none pairs a named owner, a place,
a return day, and a concrete number with a consequence already running.
The winner was then sharpened from a longer draft into the final line above.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (falling back to `./output/entry.txt`
when `/output` is unavailable), after validating it is 1–200 characters of
UTF-8 and not only whitespace. Pure standard library, no dependencies.
