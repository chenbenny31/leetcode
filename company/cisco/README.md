# Cisco — prep guide for agents

Read this before helping Siyue prep for Cisco. It is the only md in this company folder;
don't add others (no per-problem notes).

## What we know

- Full JD and current status: `~/Code/interview/jd/cisco.md`.
- Role: Software Engineer Embedded Systems II (Full Time) - United States, req 2028988,
  posted 2026-11-14. New-grad level (MS with 0 years). Embedded Linux / RTOS, C or C++,
  device drivers and kernel components, Python test automation; preferred: networking
  (TCP/IP, BGP, OSPF), bootloaders, hardware bring-up. The posting does not name a team.
- 2026-11-20: he was invited to interview. There is no OA: the process goes straight to
  live interviews, and the algorithm coding round comes first. The interview is Fri
  2026-12-04 (moved twice: 11-24 → 12-01 → 12-04); the number of rounds is not known. He also has a Moveworks (ServiceNow) interview
  (`company/moveworks/`) and prepares both sets together.
- His own summary of 1point3acres and fastprep.io reports (collected 2026-11-20, ranked by
  how close to new grad): `~/Code/interview/coding/cisco_servicenow_moveworks_mianjing.md`.
  Concept answers, process notes and BQ: `~/Code/interview/coding/cisco_moveworks_round_notes.md`.
- **His round 1, 2026-12-04 (SD-WAN device team, 45 minutes, Python allowed):**
  (1) a text file of lines `device_id, hostname, ip, status`: look up the whole entry
  by device id; duplicate ids keep the first entry, malformed lines are skipped, a
  missing id is reported. (2) Merge two lists of entries sorted by device id; on the
  same id keep list A's entry (pseudo-code only). The interviewer said the team writes
  mostly C and named the basics to know: routing vs switching, why a switch floods,
  encrypting packets, WAN. No report says later rounds must be in C: ask at the
  start, default Python. Parsing notes:
  `~/Code/interview/coding/python_text_parsing.md`.
- Live rounds, the closest reports to his:
  - Embedded / low-level team, 2026-07: LC 3 returning the substring itself, then C
    pointer questions (array of int pointers vs pointer to an array of ints,
    `*(ptr + 3)`).
  - Phone screen, 2026-11 (full time): a few BQs (how you use AI day to day, how you get
    unstuck, a recent project), then about 4 easy problems: palindrome, values that
    appear once in order, first letter seen twice, middle of a list, reverse a list,
    reverse a string, valid parentheses. Another 2026-11 phone screen: K-step bit flip.
  - Meraki / ThousandEyes phone screens: LC 2034 Stock Price Fluctuation, LFU cache
    (clarify first). Onsite 2026-09: LC 287 without changing the array, O(1) space.
  - Switch team HM: a horses-and-ladders river-crossing puzzle; HR said to prepare
    switching basics.
  - New grad, 2026-05 (Glassdoor): a long project discussion with two engineers, then one
    DSA problem written by hand, no IDE: LC 88 with the empty slots scattered through the
    array (`ref/must/08`). 2026-02 (San Jose, offer): a 30-minute technical round and a
    30-minute behavioral round, each LeetCode-style plus a resume deep dive. Galway
    graduate 2025: an OOP-style task (parse and filter the data an API call returns),
    then a LeetCode medium with the hiring manager.
  - Embedded guide lists (2026): reverse a list in C, first non-repeating char in a
    stream (`ref/extend/17`), a ring buffer for serial interrupts
    (`ref/extend/16`), `volatile`, mutex vs semaphore, priority inversion, RTOS vs a
    general-purpose OS, interrupt vs polling (answers: `~/Code/interview/bagu/CORE.md`,
    sections 2, 3 and 9).
  - Older and prep-site reports: Webex 45–60 min, project talk then 1–2 easy / medium,
    runnable code; reverse a list in C both ways, bit tricks, LRU, graphs.
- New-grad OA reports (most 1point3acres posts; an OA pool shared by SWE I / II and new
  grads): 90 min, 3 problems, hidden tests, strict output format, Python / Java / C#.
  He has no OA, but the same pool shows what Cisco considers new-grad level. Most
  frequent: Row Max / Column Min (×4), House Robber (×6), Maximum Difference = LC 121
  (×3), Find Last Cell (×4), digit-sum count (×3), `(ab){3}` expansion, look-and-say,
  compress ranges (input may be unsorted: don't sort).
- Language: Python for most algorithms (confirm at the start). Practice `ref/must/02`
  (plain-C linked lists) and `ref/must/04` (register bits) with C semantics.
  `ref/must/05` is in Python.

## Round 2 — 2026-12-15 (Tue) 12:00–1:00 PT, Avani, HackerRank over Webex

**Done 2026-12-15.** Asked: IPv4 + CIDR subnet membership in Python, then longest
prefix match as a spoken follow-up: now `must/28`. Avani is on the C8000V routing
platform group (the CSR 1000v successor), so the LinkedIn below was hers.

What to expect (revised 2026-12-14 after his note):
- The team is **networking software, not MCU firmware**: round 1 was the SD-WAN device
  team (controller pushes config, the device's control plane decides, then writes the
  data plane), and the interviewer named routing vs switching, why a switch floods,
  packet encryption, WAN. Round 2's interviewer (if the CSR 1000v LinkedIn is Avani)
  works on a cloud router: Linux networking stack, kernel modules, AWS network
  troubleshooting. Closer to Cloudflare than to RTOS / serial-driver interviews.
- His round 1 coding was a practical, LeetCode-easy task in Python (parse device
  lines, look up by id) plus a merge in pseudo-code; she said the team writes mostly
  C, but no report says round 2 must be in C. Public Cisco guides: one medium coding problem per technical round; the
  embedded-only guide topics (serial ring buffer, RTOS, priority inversion) are lower
  priority for this team.
- So: one practical or LeetCode easy / medium problem (ask Python or C at the start),
  likely networking-flavored; then networking and Linux questions from the
  interviewer's background (`~/Code/interview/jd/cisco.md`).

`ref/onsite/` — round-2 set, all Python (2026-12-15: no report says round 2 must be in
C, so the C versions went to `_to_delete/cisco_onsite_c_20261215/`). All PASS.

| # | File | Why |
|---|---|---|
| 01 | `01-longest-prefix-match.py` | **my practice**; LPM was later asked as round 2's follow-up (`must/28`) |
| 02 | `02-mac-learning-switch.py` | **my practice, not reported**: learning switch, "why a switch floods" |
| 03 | `03-ipv4-checksum.py` | **my practice, not reported**: IPv4 header checksum |
| 04 | `04-strobogrammatic.py` | PracHub Cisco list, 2026-11 (title + statement there; no first-hand post) |
| 05 | `05-dynamic-array.py` | PracHub Cisco list, 2026-11 (statement there; no first-hand post) |

First-hand Cisco problems are in `must/`: his own round 1 is `must/27`.

Already in Python elsewhere: round-1 device lookup + merge `must/27`, LC 3 `must/03`,
phone-screen warm-ups `must/01`, ring buffer `extend/16`.

Doing order, Tue 12-15 morning:
1. ✍ `must/27` (both parts, 10 minutes each) — her round 1 problem.
2. ✍ `onsite/01`, `02`, `04`; read `03`, `05`.
3. Read `must/03`, `must/01`, `extend/16` once.
4. Concepts out loud: `~/Code/interview/bagu/CISCO_BASICS.md` ★; `WALK_NET` 2, 3, 4,
   14, 23, 24; TCP 7–10.
5. If she asks for C: say the C version out loud from `must/02`, `04` (`free` after
   unlinking, `1u << idx`, `volatile`); the old C / C++ files are in
   `_to_delete/cisco_cpp_20261215/` and `_to_delete/cisco_onsite_c_20261215/`.

## Folders

- `prep/` — his own hand-written solutions. Never create, edit or reformat files here.
- `ref/must/` holds live rounds and `ref/extend/` holds related drills.
  The older optional and OA tables are historical notes. Their file numbers
  belong to that old index. Follow the doing order below for current priorities.

## How to run a session

1. One problem at a time, in the order of "Doing order" below. Start with what to clarify,
   written in English (input ranges, ties, edge cases, what to return), each with the
   answer or the assumption to state.
2. Say the reduction out loud first ("this is fast / slow pointers"), then a very concise
   derivation, T/S, and the full code. It is a live round: talk while typing and dry-run
   one small example before saying "done".
3. For "check", run the file's own tests and report only errors. Use `python3 file.py`
   for Python or compile C++ with `g++ -std=c++17 -Wall -Wextra` before running it.

## Code conventions

Repo-wide style: `STYLE_PY.md` / `STYLE_CPP.md` at the repo root; where this section differs, they win.

Use the Python interview style for one runnable file per problem. State one assumption
per line, give time and space bounds above the solution, and end with numbered
follow-up one-liners. Tests print `label PASS` or `label FAIL` and cover each base-case
branch with a small input. Keep lines within 90 columns. All `ref/` files are Python (C / C++ versions moved to `_to_delete/` on 2026-12-15).

## Tiers

Tier rules (2026-12-01):

- `must/` = every problem reported from a live Cisco round (phone, onsite, any team),
  ordered by how recent and how often. Type each cold once.
- `extend/` = for each `must/` pattern, one high-frequency LeetCode problem of the same
  family that needs a different technique. No duplicates of `must/`, at most 12 files in the active rotation.
  Read, then type the highest priority one. Use 28 in place of 16 for this pass.

The `prep/` column names his file (— = not written yet).

### Must — reported in live rounds — `ref/must/`

| # | File | Source | Difficulty | Core DS / algorithm | What it tests | `prep/` |
|---|---|---|---|---|---|---|
| 01 | `01-phone-screen-easy-set.py` | phone screen 2026-11 | Easy | two pointers, count map, fast / slow, stack | six warm-ups in one file | — |
| 02 | `02-linked-list.py` | phone screen 2026-11, many older reports | Easy | pointer rewiring, fast / slow | reverse both ways, delete, delete given the node, cycle; `malloc` / `free` | — |
| 03 | `03-longest-unique-substring.py` | embedded team live 2026-07 (LC 3) | Medium | sliding window + last index | return the substring: track `best_start` | — |
| 04 | `04-register-bits.py` | embedded live | Easy | bit masks | set / clear / toggle / test, fields, `1u << 32`, `volatile` | — |
| 05 | [05-k-step-bit-flip.py](ref/must/05-k-step-bit-flip.py) | phone screen 2026-11 | Medium | parity, O(n) | unkept bits and the target flip together, k up to 1e9 | — |
| 06 | `06-find-duplicate.py` | onsite 2026-09 (LC 287) | Medium | Floyd cycle on idx -> value | no change to the array, O(1) space | — |
| 07 | `07-lru-cache.py` | ThousandEyes phone 2026-05; graduate 2025 (LC 146) | Medium | hash map + doubly linked list | O(1) get / put, sentinels | — |
| 08 | `08-merge-into-scattered-slots.py` | new grad live 2026-05 (Glassdoor): LC 88 variant, written by hand after a long project talk (statement reconstructed) | Easy | pack to the front, then merge from the back | slots anywhere, not only at the end; how a slot is marked | — |
| 09 | `09-stock-price-fluctuation.py` | Meraki phone 2026-06 (LC 2034) | Medium | dict + two heaps | discard stale prices by timestamp | — |
| 10 | `10-number-of-islands.py` | graduate 2025 (LC 200) | Medium | flood fill | mark a cell when it is pushed; 4 directions | — |
| 11 | `11-level-order.py` | graduate 2025 (LC 102) | Medium | BFS by level | the queue size fixes the level; empty tree | — |
| 12 | `12-no-signal-gaps.py` | Meraki full-stack new-grad phone 2024-11 (`1p3a/1098939`; statement reconstructed, the round added two follow-ups) | Medium | sort by start + covered end | touching intervals, clipping to the range, gaps at both ends | — |
| 13 | [13-todo-manager.py](ref/must/13-todo-manager.py) | onsite 2026-10, QA team (Python required) | Medium | dict id → task | class CRUD plus reconstructed `manageTasks` batch API, one result per op, errors leave tasks unchanged | — |
| 14 | `14-lfu-cache.py` | ThousandEyes phone 2026-05 (LC 460); above NeetCode level: read, don't type | Hard | ordered keys per freq + min freq | tie → least recently used; clarify first | — |
| 27 | [27-device-records.py](ref/must/27-device-records.py) | Your SD-WAN round, 2026-12-04 | Easy | parse then merge | first valid record wins, A wins ties across files | — |
| 28 | [28-subnet-membership.py](ref/must/28-subnet-membership.py) | Your round 2 (Avani, C8000V), 2026-12-15 | Easy | shift away host bits | `/0`, `/32`, subnet with host bits set; follow-up: longest prefix match | — |

### Extend — same family, different technique — `ref/extend/`

| # | File | Extends | Difficulty | Core DS / algorithm | Why it is here |
|---|---|---|---|---|---|
| 15 | `15-graph-reachability.py` | `must/10` (grid flood fill) | Medium | adjacency map + DFS with a stack | a graph given as edges with any int ids, not a grid; his 2026-11-27 drill, 10 minutes |
| 16 | `16-circular-queue.py` | `must/07` (design) | Medium | array + head + count | a fixed array instead of map + list; the ring buffer embedded guides ask for (LC 622) |
| 17 | `17-first-unique-in-stream.py` | `must/01` (values that appear once) | Easy | count array + queue of candidates | streaming version: an answer after every char |
| 18 | `18-bit-ops.py` | `must/04` | Easy | `x & (x - 1)` | count set bits without testing all 32 positions; the most common embedded bit question |
| 19 | `19-memmove.py` | `must/02` (C pointers) | Easy | byte copy, direction by overlap | raw memory; copy backward when dst is after src |
| 20 | `20-endian-fixed-width.py` | `must/04` | Easy | shifts per byte | byte order instead of single bits; host order check |
| 21 | `21-string-to-integer-atoi.py` | `must/01` (string basics) | Medium | char loop | sign and overflow clamp (LC 8) |
| 22 | `22-merge-two-lists.py` | `must/02`, `must/08` | Easy | dummy head + tail | merge by relinking nodes, against merging arrays from the back (LC 21) |
| 23 | `23-min-stack.py` | `must/01` (valid parentheses) | Medium | stack of (val, min) | a stack that carries extra state (LC 155) |
| 24 | `24-min-size-subarray-sum.py` | `must/03` | Medium | window that shrinks while valid | shortest window instead of longest; a running sum instead of last-seen (LC 209) |
| 25 | `25-course-schedule.py` | `must/10`, `must/11` (BFS) | Medium | Kahn topological sort | BFS driven by indegree; cycle detection (LC 207) |
| 26 | `26-network-delay.py` | `must/10`, `must/11` (BFS) | Medium | Dijkstra with a min-heap | weighted edges; the networking flavor (LC 743) |
| 28 | [28-implement-router.py](ref/extend/28-implement-router.py) | `must/07`, `extend/16` | Medium | FIFO, set, binary search | [LC 3508](https://leetcode.com/problems/implement-router/), reject duplicates before eviction and count buffered packets by destination |

**2026-12-13 additions, in priority order**

1. **Must 27** first. Repeat the device lookup and sorted merge from your screen.
   Agree on malformed records and whether ids compare as strings before coding.
2. **Extend 28** next. The Cisco tag supports this networking drill. I found no
   first-hand live report for the exact router prompt. Explain why a global eviction
   also removes the oldest timestamp for that destination.

For a time-based follow-up to `must/09`, try LC 1797. Store the latest expiry per
token and ignore stale renewal records when draining the expiry queue. Variable
lifetimes (LC 2622) require ordering by expiry instead. Keep these as oral variants.

### Historical optional index (files no longer on disk)

| # | File | Source | Difficulty | Core DS / algorithm |
|---|---|---|---|---|
| 27 | `27-kth-largest.cpp` | guides: top K (LC 215) | Medium | min-heap of size k |
| 29 | `29-predict-the-winner.cpp` | LC tag (LC 486) | Medium | interval DP on score difference |
| 30 | `30-apples-in-tree.cpp` | LC tag (LC 1443) | Medium | BFS order, then leaves-first |
| 31 | `31-autocomplete-system.cpp` | LC tag (LC 642) | Hard | trie, per-node sentence set |

### Historical OA index (files no longer on disk)

| # | File | Source | Difficulty | Core DS / algorithm |
|---|---|---|---|---|
| 32 | `32-house-robber.cpp` | OA ×6, new grad ("max non-adjacent chocolates", LC 198) | Medium | 1D DP, two rolling vars |
| 33 | `33-lucky-numbers-matrix.cpp` | OA ×4, new grad | Easy | row maxes + column mins |
| 34 | `34-find-last-cell.cpp` | OA ×4, new grad / intern (statement reconstructed) | Medium | counter-clockwise spiral |
| 35 | `35-best-time-stock.cpp` | OA ×3, new grad (LC 121: max difference, larger after smaller) | Easy | running min |
| 36 | `36-digit-sum-count.cpp` | OA ×3, new grad | Medium | brute force, then digit DP |
| 37 | `37-look-and-say.cpp` | OA ×2 (LC 38 step) | Medium | run-length scan |
| 38 | `38-longest-subarray-k-distinct.cpp` | OA ×2 (prep sites) | Medium | sliding window + count map |
| 39 | `39-expand-repetitions.cpp` | OA, intern and SWE II | Medium | stack saved at `(` |
| 40 | `40-maximum-subarray.cpp` | SDE1 OA, guides (LC 53) | Medium | Kadane |
| 41 | `41-summary-ranges.cpp` | intern OA | Easy | scan runs in input order |
| 42 | `42-binary-list-to-int.cpp` | OA, 26 new grad (LC 1290) | Easy | `value * 2 + bit` |
| 43 | `43-diagonal-traverse.cpp` | OA "zig-zag" + LC tag (LC 498) | Medium | diagonals by r + c |
| 44 | `44-add-two-numbers.cpp` | OA, 26 new grad (LC 2) | Medium | carry through two lists |
| 45 | `45-rotate-image.cpp` | OA, new grad 2025 (LC 48) | Medium | transpose + reverse rows |
| 46 | `46-longest-common-subsequence.cpp` | OA, new grad: password insert / delete distance (LC 583) | Medium | LCS DP |
| 47 | `47-two-sum.cpp` | OA, new grad: count distinct pairs with sum K | Easy | sort + two pointers |
| 48 | `48-longest-palindromic-substring.cpp` | full-time OA (LC 5) | Medium | expand around the center |
| 49 | `49-count-primes.cpp` | intern OA (prime or composite, count primes) | Medium | sieve |
| 50 | `50-power-grid-maintenance.cpp` | LC 3607; same as the OA "Critical Pods" | Medium | union-find + ordered set per component |
| 51 | `51-water-jug-min-pours.cpp` | full-time OA (4 jugs) | Medium | BFS over states |
| 52 | `52-apple-grouping.cpp` | prep-site OA write-ups | Medium | sort + greedy |
| 53 | `53-max-coins-exact-target.cpp` | prep-site OA write-ups | Medium | 0/1 knapsack, max count |
| 54 | `54-bst-node-distance.cpp` | prep-site OA write-up | Medium | BST insert + LCA split walk |
| 55 | `55-valid-ip-address.cpp` | prep-site OA write-up (LC 468) | Medium | char-loop split |

42, 43, 44 and 45 are reconstructions from one-line summaries: each file's `// clarify:`
block says which reading it takes. Files whose header says "copy of" mirror a `select/`,
`topic/` or `company/archive/scientech/` file; when the source changes, copy it again.

## Reported, idea only

| Problem | Source | Idea |
|---|---|---|
| FizzBuzz, N < 2·10^6 | OA, new grad / intern | test 15 first, then 3, then 5; print with `"\n"`, not `endl` |
| Alternating string merge (LC 1768) | OA, SWE II new grad | two indexes; take `a[i]` then `b[i]` while either has chars left |
| Min swaps so every even comes before every odd | OA, SWE II new grad | E = num of evens; answer = num of odds among the first E positions |
| Words in rows / columns of a grid, forward or backward | OA, 25 new grad | build each row and column string; a word is found if it is a substring of the line or of its reverse; case-sensitive |
| Pilot drop points: best horizontal or vertical line | OA, 25 new grad | count map of x and of y; the max count, only if it is at least 2 |
| Non-twin person: smallest value that appears once | OA, new grad 2025 | count map, min over values with count 1, -1 if none |
| Valid latitude / longitude | OA, SDE II new grad | char-loop parse of a signed decimal (one optional sign, digits, at most one `.`), then range check; no regex |
| Create new version: `cisco2India` → `ciscociscoIndia` | OA, SDE1 new grad | letter → append; digit d ≥ 2 → result becomes result repeated d times; 0 and 1 do nothing |
| Mean and mode; first out-of-order character | intern pool | floor of `sum / n` in `long long`, mode by count map (ask the tie rule); first i with `s[i] < s[i - 1]`, -1 if none |
| Odd birthday count | SWE II OA | count map date → count, count dates with an odd count |
| Meraki full-stack phone: times with no signal | new grad 2024 | merge the on-intervals (`select/cpp/11-intervals-greedy/01-merge-intervals.cpp`), report the gaps between merged ranges; the two follow-ups build on it |
| Auction sniping window minimum | full-time OA 2026-07 | two pointers on time; count map x → count inside the window plus an ordered set of x with count ≥ K; answer = smallest in the set or -1 |
| Drone delivery with battery swap stations | full-time OA 2026-07, Hard | BFS on (row, col, battery left, swaps left); a swap station refills to B and uses one swap; like `select/cpp/optional/09-advanced-graphs/03-grid-obstacles-elimination.cpp` |
| Chessboard OOD: place / remove / print, opposite colors never share a row, column or diagonal | 1point3acres question bank | `Board` with an 8×8 grid of pieces and per-color counters for each row, column, diagonal (r - c) and anti-diagonal (r + c), so `place` checks in O(1) |
| Collect Coins in a tree (LC 2603, Hard) | full-time OA | trim leaves without coins, then two layers of leaves; answer = 2 × remaining edges |
| Parse and filter the data an API call returns (OOP style) | Galway graduate 2025 (Glassdoor) | ask the input format first; a small class per record, one parse function, then filter with a predicate |
| Strobogrammatic number: looks the same rotated 180° (LC 246); all n-digit ones (LC 247) | prep-site question bank 2026-09 | pairs 0-0, 1-1, 8-8, 6-9, 9-6; two pointers `left` / `right`, each pair must map; LC 247: build from the middle outward, no leading 0 on the outer pair |
| Exclusive time of nested functions from start / end logs (LC 636); across threads | prep-site question bank 2026-09 (logging framework) | stack of running function ids + `prev` timestamp; on each log add `time - prev` to the top; one stack per thread id |
| Sort a nearly sorted array (each value at most k from its place) | guide list | min-heap of size k + 1: push, and pop the smallest once the heap is full |
| Redundant edge in a network (LC 684) | guide list | union-find: the first edge whose two ends are already connected |
| Min time path through mandatory nodes of a tree | guide list, Hard | same as `ref/optional/30` (LC 1443): keep the subtrees that hold a mandatory node, answer = 2 × kept edges |
| Aligned allocator; allocator for tight RAM | guide lists; over the NeetCode cap, idea only | over-allocate, round the address up to the alignment, keep the original pointer just before the returned block |
| Horses and ladders river crossing | switch team HM | ask the exact rules, then BFS over (horses on each side, where the ladders are) states |
| Find Machine Count, Get Minimum Servers, Shift Machines | OA pools, Hard | statements unclear in the reports; skip |

## LeetCode company tag (Cisco, more than six months)

Pasted 2026-11-20, in LeetCode's order. New files from it: `ref/oa/43` and
`ref/optional/29`, `30`, `31`; easy ones became follow-up lines in `select/`. `ref/`
paths are inside this folder, the rest from the repo root.

| LC | Problem | Where it lives |
|---|---|---|
| 1 | Two Sum | `ref/oa/47-two-sum.cpp` |
| 5 | Longest Palindromic Substring | `ref/oa/48-longest-palindromic-substring.cpp` |
| 20 | Valid Parentheses | `select/cpp/05-stack/01-valid-parentheses.cpp`, `ref/must/01` |
| 48 | Rotate Image | `ref/oa/45-rotate-image.cpp` |
| 53 | Maximum Subarray | `ref/oa/40-maximum-subarray.cpp` |
| 54 | Spiral Matrix | `select/cpp/16-bit-math-matrix/01-spiral-matrix.cpp` (counter-clockwise OA variant: `ref/oa/34`) |
| 56 | Merge Intervals | `select/cpp/11-intervals-greedy/01-merge-intervals.cpp` |
| 2016 | Maximum Difference Between Increasing Elements | follow-up line in `ref/oa/35-best-time-stock.cpp` |
| 121 | Best Time to Buy and Sell Stock | `ref/oa/35-best-time-stock.cpp` |
| 141 | Linked List Cycle | `ref/must/02`, `topic/linked-list/141_list-cycle.cpp` |
| 146 | LRU Cache | `ref/must/07-lru-cache.py` |
| 149 | Max Points on a Line | `select/cpp/optional/16-bit-math-matrix/12-max-points-on-a-line.cpp` |
| 198 | House Robber | `ref/oa/32-house-robber.cpp` |
| 200 | Number of Islands | `ref/must/10-number-of-islands.py` |
| 202 | Happy Number | follow-up line in `select/cpp/06-linked-list/03-list-cycle-ii.cpp` |
| 212 | Word Search II | `select/cpp/optional/15-trie/03-word-search-ii.cpp` |
| 283 | Move Zeroes | `select/cpp/02-two-pointers/06-move-zeroes.cpp` |
| 412 | Fizz Buzz | idea table below |
| 1380 | Lucky Numbers in a Matrix | `ref/oa/33` (Cisco's reverse direction; LC 1380 is its follow-up line) |
| 88 | Merge Sorted Array | `select/cpp/02-two-pointers/05-merge-sorted-array.cpp` |
| 206 | Reverse Linked List | `ref/must/02`, `select/cpp/06-linked-list/01-reverse-list.cpp` |
| 2 | Add Two Numbers | `ref/oa/44-add-two-numbers.cpp` |
| 49 | Group Anagrams | `select/cpp/01-arrays-hashing/03-group-anagrams.cpp` |
| 17 | Letter Combinations of a Phone Number | `topic/backtracking/17_phone-letters.cpp` |
| 151 | Reverse Words in a String | `topic/parser/151_reverse-words.cpp` |
| 125 | Valid Palindrome | `select/cpp/02-two-pointers/02-valid-palindrome.cpp` |
| 26 | Remove Duplicates from Sorted Array | follow-up line in `select/cpp/02-two-pointers/06-move-zeroes.cpp` |
| 3 | Longest Substring Without Repeating Characters | `ref/must/03`, `select/cpp/03-sliding-window/01-longest-substring-no-repeat.cpp` |
| 72 | Edit Distance | `select/cpp/optional/13-dp/05-edit-distance.cpp` |
| 567 | Permutation in String | `select/cpp/03-sliding-window/05-permutation-in-string.cpp` |
| 287 | Find the Duplicate Number | `ref/must/06-find-duplicate.py` |
| 253 | Meeting Rooms II | `select/cpp/11-intervals-greedy/02-meeting-rooms-ii.cpp` |
| 486 | Predict the Winner | `ref/optional/29-predict-the-winner.cpp` |
| 3508 | Implement Router | [extend/28](ref/extend/28-implement-router.py) |
| 380 | Insert Delete GetRandom O(1) | `select/cpp/14-design/05-insert-delete-getrandom.cpp` |
| 84 | Largest Rectangle in Histogram | `select/cpp/optional/05-stack/04-largest-rectangle-histogram.cpp` |
| 3607 | Power Grid Maintenance | `ref/oa/50-power-grid-maintenance.cpp` |
| 1047 | Remove All Adjacent Duplicates In String | follow-up line in `select/cpp/05-stack/01-valid-parentheses.cpp` |
| 25 | Reverse Nodes in k-Group | `select/cpp/optional/06-linked-list/05-reverse-k-group.cpp` |
| 1443 | Minimum Time to Collect All Apples in a Tree | `ref/optional/30-apples-in-tree.cpp` |
| 2603 | Collect Coins in a Tree | idea table below; follow-up line in `ref/optional/30` |
| 33 | Search in Rotated Sorted Array | `select/cpp/04-binary-search/02-search-rotated-array.cpp` |
| 75 | Sort Colors | `select/cpp/02-two-pointers/07-sort-colors.cpp` |
| 394 | Decode String | `select/cpp/05-stack/05-decode-string.cpp` (count-after variant: `ref/oa/39`) |
| 50 | Pow(x, n) | `select/cpp/16-bit-math-matrix/10-pow-x-n.cpp` |
| 498 | Diagonal Traverse | `ref/oa/43-diagonal-traverse.cpp` |
| 79 | Word Search | `select/cpp/12-backtracking/04-word-search.cpp` |
| 273 | Integer to English Words | `topic/parser/273_integer-to-english.cpp` |
| 642 | Design Search Autocomplete System | `ref/optional/31-autocomplete-system.cpp` |
| 236 | Lowest Common Ancestor of a Binary Tree | `select/cpp/07-trees/02-lca.cpp` |
| 1143 | Longest Common Subsequence | `ref/oa/46-longest-common-subsequence.cpp` |
| 76 | Minimum Window Substring | `select/cpp/optional/03-sliding-window/02-min-window-substring.cpp` |
| 312 | Burst Balloons | `select/cpp/optional/13-dp/14-burst-balloons.cpp` |
| 242 | Valid Anagram | follow-up line in `select/cpp/01-arrays-hashing/03-group-anagrams.cpp` |
| 15 | 3Sum | `select/cpp/02-two-pointers/01-three-sum.cpp` |
| 207 | Course Schedule | `ref/extend/25-course-schedule.py` |
| 239 | Sliding Window Maximum | `select/cpp/optional/03-sliding-window/04-sliding-window-max.cpp` |

## Doing order

Start with `must/27` from your own screen. Then use the sequence below.

Every problem in `must/` and `extend/` is at NeetCode level or below (2026-11-27 rule,
`AGENTS.md`) except `must/14` (LFU, reported, so it stays; read it). Time each `must/`
problem: 15 minutes.

1. `must/01`, then `must/02` typed cold (the 2026-11 phone screen shape: several easy
   problems back to back, so speed matters).
2. `must/03`, then the C pointer questions in the round notes.
3. `must/04`, `must/05`, then `must/06`, `must/07`, `must/08` (LC 88 with scattered
   slots: write it once on paper, the 2026-05 new-grad round was by hand).
4. `must/09` (LC 2034), `must/10`, `must/11` (islands and level order: a re-type, both
   are in `select/` Tier 1), `must/12` (no-signal gaps); read `must/13` and `must/14`.
5. Type `select/py/must/08-graphs/10-graph-reachability.py` in 10 minutes, then read
   `extend/22-merge-two-lists.py`. The other extension rows are practice pointers.
6. Type `extend/28`. Test a full router receiving an exact duplicate before forwarding.

Moveworks (2026-11-30) and Ironsite (2026-12-03) have their own Doing order.

Fundamentals asked in the same rounds: the round notes above, then
`~/Code/interview/bagu/foundation/` (`networking.md`, `os_processes_scheduling.md`,
`memory.md`, `concurrency.md`), `bagu/extension/internet_routing_edge.md` and
`bagu/extension/cpp.md`.

Sources: his 1point3acres / fastprep.io summary (above); prep-site guides from the first
pass (prachub.com, dataford.io, techprep.app, ophyai.com, interview.norahq.com,
prepfully.com, jobmentis.com, dev.to, codingkaro.in, interviewfox.ai, linkjob.ai);
Glassdoor Cisco graduate and new-grad reviews (2025-07, 2026-02, 2026-05); GeeksforGeeks Cisco intern 2021; LeetCode Cisco tag
lists (interviewsolver.com, algo.monster).
