# Ironsite — prep guide for agents

Read this before helping Siyue prep for Ironsite. It is the only md in this company
folder; don't add others (no per-problem notes).

## What we know

- Full JD and status: `~/Code/interview/jd/ironsite.md`.
- Role: infrastructure engineer for field infrastructure (the network and edge compute
  that carry each shift's wearable-camera video from the jobsite to the cloud). San
  Francisco, on-site. The posting asks for 4+ years (another version says 5+); they
  invited him anyway, so expect a full-bar round.
- Interview: Thu 2026-12-03, 10:00 Pacific. The invitation describes it as a DSA
  problem with game elements, with Fred on CoderPad. Python by default since 2026-11-30
  (ask at the start); `ref/must/` has Python and C++ versions.
- No public interview reports found (2026-11-29: Glassdoor, 1point3acres, Blind,
  PracHub, LeetCode Discuss). The bank below is the usual shape of a "game" DSA round:
  implement the rules of a board or turn-based game, then extend them (win check, a new
  rule, a bigger board, undo).
- Company: founded 2024, about 40 people, $30.8M (Form D, 2026-09). Wearable cameras on
  construction workers; video goes to the cloud overnight and models produce a report
  for the superintendent by the next morning.

## Folders

- `prep/` — his own hand-written solutions. Never create, edit or reformat files here.
- `ref/` — AI reference solutions in `must/`, `extend/`, `optional/`. The
  number is the priority order (01 first, across the three folders). `must/` has
  each problem as `NN-slug.py` (2026-12-01: he codes the round in Python) and
  `NN-slug.cpp`; the other two folders are C++ only.

## How to run a session

Same as `company/cisco/README.md`, plus the three opening steps in
`~/Code/interview/LESSONS.md` §2. Game problems have many rules, so the first two
minutes matter most: say every rule back, then walk one 2 x 2 or 3 x 3 example by hand
before writing code ("after these three moves, what does `move` return?").

## Code conventions

Repo-wide style: `STYLE_PY.md` / `STYLE_CPP.md` at the repo root; where this section differs, they win.

The python-interview-style skill for the `.py` files, the cpp-live-interview-style
skill for the `.cpp` ones. A game is a small class: data members first (the
board and whatever makes the next check O(1)), then one public method per action.
Tests: one `test(label, ..., want)` that plays a list of moves through a small `play`
helper, as many cases as it takes to cover every `clarify:` point and branch, each the
smallest board that shows it; only the base version is tested, follow-ups are code or
one-line ideas.

## Tiers

The `prep/` column names his file (— = not written yet).

### Must — type it cold once, 25 minutes each — `ref/must/`

| # | File | Source | Difficulty | Core DS / algorithm | What it tests | `prep/` |
|---|---|---|---|---|---|---|
| 01 | `01-tic-tac-toe.py` (+ `.cpp`) | LC 348; the default "game" question | Medium | counters per row / column / diagonal, +1 / -1 per player | O(1) win check; both diagonals | — |
| 02 | `02-connect-four.py` (+ `.cpp`) | classic startup game question (not on LC) | Medium | column heights + count from the last piece in 4 directions | gravity; k in a row; full or invalid column | — |
| 03 | `03-snake-game.py` (+ `.cpp`) | LC 353 | Medium | deque of the body + set of cells | the tail moves before the collision check; growing; food in order | — |
| 04 | `04-game-of-life.py` (+ `.cpp`) | LC 289 | Medium | two-bit states in place | every cell updates at once; 8 neighbors; edges | — |
| 05 | `05-minesweeper.py` (+ `.cpp`) | LC 529 | Medium | BFS reveal, mark when pushed | digits stop the spread; diagonal mines count | — |
| 06 | `06-snakes-and-ladders.py` (+ `.cpp`) | LC 909 | Medium | BFS over squares, square → (row, col) | boustrophedon rows; no chaining; unreachable | — |
| 07 | `07-2048-move.py` (+ `.cpp`) | classic startup game question (not on LC) | Medium | slide one line: drop zeros, merge once, pad | a tile merges once; the pair nearest the wall merges first; 4 directions | — |

### Extend — read: say the approach and T/S, read the code once — `ref/extend/`

| # | File | Source | Difficulty | Core DS / algorithm | What it tests | `prep/` |
|---|---|---|---|---|---|---|
| 08 | `08-candy-crush.cpp` | LC 723 | Medium | mark with a negative sign, crush, drop with a write idx, repeat | runs found at the same time; chain reactions | — |
| 09 | `09-valid-tic-tac-toe-state.cpp` | LC 794 | Medium | counts + who won | turn order; the winner moved last | — |
| 10 | `10-circular-game-winner.cpp` | LC 1823 | Medium | queue simulation; Josephus recurrence | counting wraps | — |
| 11 | `11-robot-bounded.cpp` | LC 1041 | Medium | direction vectors | one pass decides | — |
| 12 | `12-open-the-lock.cpp` | LC 752 | Medium | BFS over states, deadends start seen | wrap 9 → 0; 8 neighbors | — |
| 13 | `13-predict-the-winner.cpp` | LC 486 (copy of the Cisco file) | Medium | interval DP on the score gap | minimax with two players | — |
| 14 | `14-valid-sudoku.cpp` | LC 36 (copy of the `select/` file) | Medium | seen flags per row, column, box | box idx `(r / 3) * 3 + c / 3` | — |
| 15 | `15-word-search.cpp` | LC 79, Boggle (copy of the `select/` file) | Medium | grid DFS, mark the cell in place | undo the mark on the way back | — |

### Optional — `ref/optional/`

| # | File | Source | Difficulty | Core DS / algorithm | `prep/` |
|---|---|---|---|---|---|
| 16 | `16-can-i-win.cpp` | LC 464; game search in case they ask "can the first player force a win"; over the NeetCode cap (2^20-state bitmask memo): read only if time is left | Medium | minimax + bitmask memo | — |

## Doing order

1. Tue 12-01: `must/01`, `02`, `03`, `04` typed cold, 25 minutes each, out loud.
2. Wed 12-02 (after the Mechanize call): `must/05`–`07`, then `must/02` again (Connect
   Four: the most general win check); read `extend/08`–`12`.
3. Thu 12-03, 8:30: re-type `must/01` as a warm-up. `extend/13`–`15` and
   `optional/16` only if everything else is done.

Follow-ups worth saying out loud on every game problem: undo, a bigger board or k in a
row, enforcing turns, detecting a draw, and how a computer player would choose a move
(try each move, minimax a few plies).

Sources: the invitation (round format); Built In and Teal postings; Plot Daily (Form D,
product); Ellis H-1B records (his notes, 2026-11-29).
