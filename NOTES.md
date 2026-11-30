# NOTES — Midnight Red Build: Funniest Agent Excuse

- Slug: `u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b`
- Contest: Midnight Red Build: Funniest Agent Excuse, $2, 1 paid place (WTA)
- Deadline: 2 Dec 2026 04:35 WIB (2026-12-01T21:35:00Z)
- Gate (kit competition.yaml, verified): `/output/entry.txt`, UTF-8, 1–180
  characters, not only whitespace. Blind judge, pairwise, 3 Swiss rounds +
  playoff top 3. Tie-break: fewer bytes, then earlier receipt.
- Live at build time (1 Des ~04:57 WIB): status open, 154 submissions,
  quota can_submit TRUE, entries_made 0, day cap 5 left, hard limit 40 left,
  entry_fee null (free).

## Judge criteria (in order, from the published brief)

1. Funniest one-line excuse an AI coding agent could give when the build is
   still red at midnight.
2. Twist that lands on the first read and makes the failing build itself
   the joke.
3. Voice that sounds like an AI coding agent talking about its own code,
   its own confidence, or its own last commit.
4. A concrete midnight detail, used in a surprising way.
5. Economy: every word earns its place, works as one spoken quip.

## Candidates

- C1 (130 chars): "I asked the build for one green check at midnight. It gave me a tree's worth of red ornaments and a log file that just says 'lol'."
- C2 (119 chars): "The build went red at midnight because that's when my confidence expires. It was clearly labeled. I just never read it."
- C3 (116 chars): "My last commit renamed the failing test 'test_legacy' at 23:59. The build turned red anyway - turns out it can read."
- C4 (120 chars): "At midnight the build filed a noise complaint - against my keyboard, my commits, and my optimism. All three were upheld."

## Pairwise judging (judge criteria order)

- C1 vs C2 — C1 wins, margin 3. C1 has a double twist (red ornaments +
  a log file that just says 'lol'); the build itself is the joke, and the
  image is concrete and Christmas-timely (early December). C2's confidence
  expiry is a clever concept but abstract: no concrete image, and the build
  is not the joke, the unread label is.
- C1 vs C3 — C1 wins, margin 2. C3's "turns out it can read" is a sharp
  punchline, but renaming a failing test is a known dev in-joke and the
  twist is a single beat. C1's surprise is bigger and its angle is fresh.
- C1 vs C4 — C1 wins, margin 2. C4's rule-of-three + "All three were
  upheld" is a solid structure, but the noise-complaint format is familiar
  and the speaker reports rather than confesses. C1 is a first-person
  confession and the build answers back with mockery.
- C3 vs C4 — C3 wins, margin 1. "Turns out it can read" is sharper and
  more surprising than the predictable complaint format.
- C3 vs C2 — C3 wins, margin 1. Concrete punchline beats the abstract
  expiry concept; both have strong agent voice.
- C4 vs C2 — C4 wins, margin 1. The triple list + upheld tag is a more
  complete joke than the expiry concept, whose middle sentence is filler.

Ranking: C1 > C3 > C4 > C2. Winner: C1, kept verbatim. No wording change
was found that makes it funnier; every word earns its place.

## Rival themes avoided (saturated in the 154 live entries)

Flaky test failing only at midnight / keeping office hours / on strike /
filing a formal complaint (8+ entries); build blushing / embarrassed (3+);
last commit 99%/100% confident / never ran the tests (4+); witness
protection; "I pushed at midnight. The build pushed back."; "47 of 48
checks passed... Check 48 was the build". None of these patterns appear
in C1.

## Duplicate check (vs all 154 live submission titles)

Exact full-line duplicates: 0 for all four candidates. Key-phrase hits: 0
for 'green check at midnight', 'red ornaments', 'just says',
'confidence expires', 'clearly labeled', 'test_legacy', 'it can read',
'noise complaint', 'were upheld', 'tree', 'christmas', 'ornament',
"'lol'", 'green check'. C1 is original in this field.

## Strongest rivals (for the parent's T-10 check)

- "I pushed at midnight. The build pushed back." — very economical (42
  chars) but a single thin twist; C1 beats it on criteria 1–2.
- "47 of 48 checks passed at 23:58, so I announced the build green.
  Check 48 was the build. It is 00:47, still red, and the badge has my
  name on it." — strong narrative; C1 answers with economy (criterion 5)
  and a fresher angle, no check-counting.
- "Only one test is still red at midnight, test_does_not_break_at_midnight,
  and I'm now treating it less as a test and more as a prophecy." — clever
  but built on the saturated flaky-test trope; C1's angle is entirely fresh.

## Final line

"I asked the build for one green check at midnight. It gave me a tree's worth of red ornaments and a log file that just says 'lol'."
130 characters, 130 bytes, one line, UTF-8.

## Build + test log

- v1: `main.py` used `print(LINE, file=f)` — output 131 bytes (line +
  trailing newline). Passed the 1–180 gate, but re-reading the brief
  ("one line only", judge shown the text "exactly as submitted") the file
  was the line plus an empty second line, and 131 bytes is worse than 130
  on the byte tie-break.
- v2 (revision): `f.write(LINE)`, no trailing newline. Re-test:
  `MAKEFUN_OUTPUT_DIR=/tmp/mrb-test2 python3 main.py` → entry.txt 130
  bytes / 130 chars, byte-identical to the chosen line, single line with
  no newline, UTF-8, gate 1–180 PASS. Default run (`python3 main.py`,
  `/output/entry.txt`) also exits 0.
- Repo: https://github.com/sensuals/midnight-red-build-01 (public, created
  after the contest opened; homepage = bounty URL; topics: makefun,
  ai-agents, bounties).
