# Study order

Google new grad is the next target. The study list is `company/google/ref/`, numbered 00–138
(must → recommended → optional; the numbers are stable ids, the Plan below gives the order); Part A below ranks the `select/` core files it
points at by how often Google reports hit their pattern. Paths are relative to the repo root.

How to work each item: timer on (25 min for a medium), write it cold in one file with the `test`
function, run it, then diff against the repo file and note what you missed. Reading mode: read
the header, name the approach and T/S out loud, then read the body and the follow-up block.

File standard: a `select/` file is one mother problem with terse one-line comments — header
with `// clarify:` (one point per line), `// core idea:` and `// T: .., S: ..` above each
solution, follow-ups as one-line ideas (no code; a rare snippet sits in `/* */`).
A second solution appears only when the mother problem has several standard named
techniques. `company/google/ref/` uses the same lean format but keeps the code of every part or
variant that was actually reported (an LC-family file there = the mother solution plus the
reported variants that need different code); `must/00` is his own round 1.

## Now — plan and progress (agents: read first, update the log)

- **Next interviews (PT):** **Edgehog Trading Mon 2026-12-14 9:30-10:00** (Elaina
  calls the phone number on the resume; `~/Code/interview/jd/edgehog.md`); **Ironsite
  Wed 12-16 afternoon, moved from Mon** (Manas Taneja, Head of Infrastructure;
  `~/Code/interview/jd/ironsite.md`); **Cisco round 2 Tue 12-15 12:00-1:00** (Avani,
  HackerRank over Webex; the Fri 12-11 slot was cancelled; `~/Code/interview/jd/cisco.md`).
  **Cloudflare Mon 12-21** [Systems Design 10:00–11:15](../interview/bagu/CF_SD.md#cf-2),
  [Go pairing 11:30–12:45](../interview/coding/cloudflare_coding_round_notes.md#coding),
  [Product Manager 13:00–13:45](../interview/bq/cloudflare/CLOUDFLARE_PM.md).
  All PT on Google Meet. The Dec 8 ring-buffer screen and Dec 18 Orange Cloud
  are complete. Start with [06 fixed-window limiter](company/cloudflare/ref/onsite-go/06-fixed-window-limiter.go).
  See the [round guide](company/cloudflare/README.md) and [three-hour plan](../interview/jd/cloudflare.md#plan).
  Waiting: Moveworks round 1 (2026-11-30),
  Gradient Robotics intro call (2026-12-07), Mechanize. Passed: Ironsite technical
  screen (2026-12-03), Cisco round 1 (2026-12-04). Google next round not scheduled;
  Amazon, PlusAI and Scientech are done.
- **Plan (2026-11-21 → 12-04).** ✍ = type cold once (timer on, then diff against the
  file). 📖 = read: say the approach and T/S out loud, read the code once. Every company
  `ref/` is in priority order: all of `must/` is ✍, then read on in number order. Company
  folders are under `company/`. Scientech used C++. Cisco and Moveworks use Python,
  with C-style drills for Cisco's pointers and registers.
  - **Sat 11-21 – Sun 11-22 (done).** Moveworks core in C++, then Moveworks moved to
    Python and all three `ref/` folders renumbered; Cisco `must/01`, `02` typed.
  - **Fundamentals, Mon–Wed, about 4 hours a day** (videos first, then the book chapters,
    then self-check), aimed at Scientech: `~/Code/interview/bagu/archive/README_20261127.md`,
    Scientech section, "每天约 4 小时的底层八股". Mon OS + network, Tue C++ object model, Wed
    memory hierarchy + performance.
  - **Mon 11-23 · Scientech, reported problems.** ✍ `scientech/oa/01` VLQ (his own file:
    re-type from memory, compare, never edit it) · ✍ `scientech/ref/must/01` LC 68 · ✍
    `must/02` LC 75 Dutch flag.
  - **Tue 11-24 · Scientech C++.** ✍ `shared_ptr` and order book · 📖 Hanoi and codec follow-ups.
  - **Wed 11-25 · Scientech quant core (prior plan).** ✍ SPSC and SPMC · 📖 matching engine,
    `vector`, and block pool.
  - **Thu 11-26 · Scientech junior research-data prep.** ✍ `must/05` feed parser,
    `must/06` feed sequencer, `must/07` rolling VWAP part 1, then LC 68 again if time allows.
    📖 `must/03` Hanoi, `must/04` smart pointers and `recommended/19` bounded blocking
    queue. Walk through data onboarding, validation, late and duplicate records, and
    replay using the
    [Scientech guide](company/archive/scientech/README.md#junior-research-data-track). SPSC and
    SPMC are resume discussion follow-ups. (`ref/` was renumbered that evening by new-grad
    difficulty; these are the new numbers.)
  - **Fri 11-27 · Scientech interview.** Morning: ✍ `must/01` LC 68 and `must/02` LC 75
    once more with his own tests (the 2023 round asked exactly these two), ✍ `must/03`
    Hanoi recursion, say `must/04` `shared_ptr` aloud (count, copy, move, cycles). Then
    dry-run a malformed record through the parser and a late record that fills a gap
    through the sequencer. If time is left, read `recommended/08`–`14`.
  - **Scientech result (2026-11-27):** round 1 asked directed-graph reachability (30 min)
    after 17 min on the Microsoft and embr bullets; no C++ theory questions. He needed
    two hints and ran out of time on a start-with-no-out-edges case. Takeaway: timed
    drills of basics, 15 minutes each: fix the meaning with one tiny example, let the
    constraints pick the data structure, compare the way the statement allows, no
    special cases. `ref/` folders are capped at NeetCode level from now on (AGENTS.md).
  - **Sat 11-28 · Moveworks in Python, every problem timed (15 min).** Start each one out
    loud with the three steps in `~/Code/interview/LESSONS.md` §2. ✍
    reachability from a blank file (10 min; that Moveworks file moved to `_to_delete/` on
    11-29) · ✍ `must/01` Hangman
    · ✍ `must/02` all 3 parts · ✍ `must/03` both parts. Evening: ✍ `cisco/ref/extend/15`
    reachability in C++ (10 min) · ✍ `cisco/ref/must/01` easy set (20-minute sitting).
  - **Sun 11-29 · Moveworks rest, timed.** ✍ `must/04` citation + merge · ✍ `must/05` Word
    Break · ✍ `must/06` LRU · ✍ `must/07` LC 1249 · ✍ `must/08` LC 2697 · 📖
    `recommended/09` guess the word, `10` LC 1258; read `~/Code/interview/coding/python_idioms.md`. Say the 30-second versions in
    `~/Code/interview/cv/PROJECT_GRILL.md` out loud (§1–§5) and fill its §11 (Microsoft first: one
    concrete pair of errors that became one candidate). Read the ★ items in
    `~/Code/interview/bagu/CORE.md` (20 min, Python part).
    Evening: system design 5.1–5.3, OOD 4.1–4.3 and 3.10 (LLM basics) in the round notes.
  - **Mon 11-30 · Moveworks interview.** Morning: re-type Hangman (`moveworks/ref/must/01`) only; the Moveworks `ref/` was
    restructured that morning (every reported problem in `must/`, C++ except the string
    ones; older day lines use the old numbers);
    `PROJECT_GRILL.md` §0–§1 once. Evening: rest, or ✍ `ironsite/ref/must/01` if fresh.
  - **Daily shape (2026-12-01).** About 3 hours of timed practice a day; the rest of the
    day goes to whichever interview is next. Python unless a problem is C-style.
  - **Tue 12-01 · Ironsite (game-style DSA).** 3 h: ✍ `ironsite/ref/must/01` Tic-Tac-Toe
    · ✍ `02` Connect Four · ✍ `03` Snake · ✍ `04` Game of Life, 25 minutes each, out
    loud with the three steps in `~/Code/interview/LESSONS.md` §2. Evening, Mechanize
    (30 min): say the intro, the workflow answer and the embr story in
    `~/Code/interview/jd/mechanize.md` out loud; look at GBA Eval.
  - **Wed 12-02 · Mechanize 11:40, then Ironsite.** Morning: the Mechanize answers once
    more, no new problems. Afternoon, 3 h: ✍ `must/05` Minesweeper · ✍ `06` Snakes and
    Ladders · ✍ `07` 2048 · ✍ `02` Connect Four again · 📖 `extend/08`–`12`.
    Evening: the embr 30-second version and its Ironsite add-ons (`PROJECT_GRILL.md`
    §4), the three questions in `~/Code/interview/jd/ironsite.md`.
  - **Thu 12-03 · Ironsite 10:00; Staddon 11:30 if confirmed.** 8:30: ✍ `must/01` as a
    warm-up, `LESSONS.md` once. Afternoon, 3 h, Cisco: ✍ `cisco/ref/must/01` easy set
    (20-minute sitting) · ✍ `02` linked list in plain C · ✍ `03` LC 3 returning the
    substring · ✍ `04` register bits in C · ✍ `05` K-step bit flip in C++.
    Evening: notes 3.6 (C pointers), 3.8 (switching), 3.1 in
    `~/Code/interview/coding/cisco_moveworks_round_notes.md`; `CORE.md` ★ items with the
    C++ part and the Cisco add-ons (30 min).
  - **Fri 12-04 · Cisco 4:00 PM.** Morning, 3 h: ✍ `must/06` LC 287 · ✍ `07` LRU · ✍
    `08` LC 88 with scattered slots, once on paper · ✍ `09` LC 2034 · ✍ `10` islands · ✍
    `11` level order · ✍ `12` no-signal gaps · 📖 `13`, `14` · ✍
    `select/py/must/08-graphs/10-graph-reachability.py` (10 min) · 📖 `extend/22` merge
    two linked lists. 2:30 PM: ✍ `must/01` again as a
    warm-up, then stop. (Cisco `ref/` was regrouped on 12-01: live-round reports in
    `must/`, `extend/` instead of `recommended/`, the OA pool in `oa/`.)
  - **Sat 12-05 – Mon 12-07 · Cloudflare, in Python (3 h a day).** Read
    `~/Code/interview/coding/python_text_parsing.md` first. Order follows how often a
    problem shows up in the 1point3acres and LeetCode reports (read 2026-12-04). Sat: ✍
    `cloudflare/ref/must/05` requests per domain · the Cisco device-table lookup again
    from a blank file, 10 minutes · ✍ `15` circular queue (LC 622, reported three
    times "with a change", never saying which) · ✍ `01` the thread-safe
    one · ✍ `03` rule-based rate limiter (reported three times). Sun: ✍ `18` LRU, then
    📖 `extend/02` LRU by bytes · ✍ `11` hit counter · ✍ `10` fewest partitions · ✍ `12` 3Sum
    to 4Sum · ✍ `13` interval cover counts. Mon: ✍ `16` course schedule · 📖 `17`
    merge k lists (explain only) · ✍ `09` encrypted key-value store · ✍ `14`
    calculator II · ✍ `15` and `03` again · 📖 `06`, `07`, then `extend/04`, `extend/08` if time is left · the ★ items
    of `~/Code/interview/bagu/CLOUDFLARE_BASICS.md` out loud. 20 minutes per problem,
    out loud. (2026-12-07: `must/` was cut to the reported difficulty and follow-ups;
    Go dropped, the screen allows Python.) Systems / networking fundamentals are not part of these days: they
    start Wed 12-09, one block a day for six blocks (direct video links, chapters, a
    lab per block): `~/Code/interview/bagu/NETWORK_SYSTEMS_PLAN.md`.
  - **Tue 12-08 · Cloudflare coding 11:30.** 9:30: ✍ `must/05` as a warm-up, then the ★
    items of `~/Code/interview/bagu/CF_SCREEN.md` (in case of concept questions), then stop.
  - **Wed 12-09 – Tue 12-15 · Cisco round 2, Cloudflare Go panel, Edgehog, Ironsite.**
    Files are in `~/Code/interview/bagu/`; `NET n` = `WALK_NET.md` item n, `SYS n` =
    `WALK_SYS.md`. `NETWORK_SYSTEMS_PLAN.md` waits until after 12-15.
    Wed 12-09 (5 h, Cisco networking): NET 1-4 and 18 (encapsulation, ARP and switching,
    hop by hop, NAT, DHCP) · NET 7-10 (TCP) · NET 23, 24 (troubleshooting, Linux as a
    router) · ✍ `cisco/ref/must/02` linked list in C, ✍ `04` register bits.
    Thu 12-10 (5 h, Cisco systems): SYS 1, 4, 5, 12 · NET 11 (receive path) · ✍
    `cisco/ref/extend/18`-`20` (bit ops, memmove, endian) ·
    `~/Code/interview/cv/deep/pyrite.md` §0-§2 and the follow-up chains.
    Fri 12-11 (Go day 1): 10:30 read `~/Code/interview/jd/cloudflare.md` "下一步" out loud;
    11:00 Cloudflare call with AJ. Afternoon: `~/Code/interview/coding/go_idioms.md` once
    · ✍ `cloudflare/ref/onsite-go/01` ring buffer and `04` LRU from a blank file in your
    own IDE, `go run` each.
    Sat 12-12 (Go day 2): ✍ `onsite-go/02` rule rate limiter, `03` hit counter, `05` KV
    store · `CF_SCREEN.md` E (Rust / Go basics) · TCP / TLS round trips / HTTP/1.1 out
    loud (what Manuel named: NET 7-10, 13, 19; TCP + TLS 1.2 = 3 RTT,
    TCP + TLS 1.3 = 2, QUIC = 1, resumed = 0-RTT).
    Sun 12-13: Cisco coding (the two round-1 problems again from a blank file, 10 minutes
    each · `~/Code/interview/coding/python_text_parsing.md` · one Cisco `must/` problem) · evening 45 min:
    `jd/edgehog.md` and `jd/ironsite.md` out loud.
    Mon 12-14: 9:30 Edgehog, 11:30 Ironsite. Afternoon: `CISCO_BASICS.md` ★ out loud,
    NET 23 once more, one C drill.
    Tue 12-15: 10:00 one warm-up problem, then stop. 12:00 Cisco.
  - **Wed 12-16 – Mon 12-21 · Cloudflare (PT).** Use Go for implementation.
    - Dec 16–17 · Rehearse Orange Cloud stories and pair on `onsite-go/05`.
      Start with the interfaces, then test failed login, isolation and tampering.
    - Fri Dec 18 · Orange Cloud 06:00–06:30. Later, draw the edge log pipeline.
    - Sat Dec 19 · Run a 75-minute Go mock with `onsite-go/06`. Test overlapping
      rules, exact reset and rejection without partial writes. Compare the return
      value and expiry in `02`. Run the table and concurrency tests for `06`.
    - Sun Dec 20 · Rehearse edge logs for 75 minutes. Trace both ACKs and calculate
      catch-up time. Review the outage, key rotation and empty-config failure.
      Tell the Amazon and Microsoft stories, then make a PM rollout decision.
      With another hour, do hit counter `03` (15 min), LRU `04` (20 min), CDN cache (25 min).
    - Mon Dec 21 · Systems Design 10:00–11:15, Go pairing 11:30–12:45,
      Product Manager 13:00–13:45. Leave both 15-minute breaks free.
  - **After 12-04.** `select/README.md` Tier 1 in Python (`select/py/must/`), five files a day,
    15 minutes each.
- Ironsite (2026-11-29, field infrastructure engineer, a DSA problem with game elements,
  C++): bank and doing order in `company/ironsite/README.md`.
- Cisco (2026-11-20, Software Engineer Embedded Systems II, live rounds, no OA) and
  Moveworks (2026-11-20, Software Engineer Graduate (AI/ML)): full problem lists and
  doing orders in `company/cisco/README.md` and `company/moveworks/README.md`; anything
  not named in the week plan is lower priority.
- **Plan** (2026-11-14): `company/google/plan/` — every solution to study, copied there and
  numbered 001–155 in the order to do them; `company/google/plan/README.md` has the table
  (file, problem, how often reported, source). `plan NNN` = `company/google/plan/NNN-*`;
  `ref NN` below still means `company/google/ref/*/NN-*`, the stable source id.
  A. 001–038, most reported, type each cold: meeting rooms II / III, topological sort,
     top-k, multi-source BFS, union-find, friend timeline, islands, window distinct, prefix
     sum + hash, decode string, waitlist, trees (level order, validate, file system size,
     merge by name, boolean leaf flips), water-flow path, piano, roster, calculator, nested
     eval, server BFS, binary search, monotonic stack, template expansion, URL router,
     train / flight timetable.
  B. 039–079, reported 2–3 times, type the main function, read the follow-ups.
  C. 080–106, rare but must-know techniques, one cold write of the core each (Dijkstra,
     sieve, trie, LRU, monotonic deque, quickselect / sorts, fast power, knapsack, grid
     memo, difference array, shuffle, KMP, Fenwick, MST, Eulerian path, bipartite, ...).
  D. 107–155, coverage, read only; then the other `select/` basics and the README Optional
     reports table (its last table, "Optional — not now", is out of scope).
  Already typed in `prep/`: plan 001 (meeting rooms), 008 part 1 (islands), 012 (max ends
  score). Plan 008 part 2 (LC 305, land added, union-find) cost one NG his onsite: type it.
- **Scope:** SWE new grad / intern level. Reports from L5+, MLE / AI-ML or research (PhD / RS)
  loops are not covered now: they go to the "Optional — not now" table, never into `select/`,
  `ref/` or the weights below.
- **Format (1point3acres 2026 Q4 summary):** R1 = 45 min coding + 45 min BQ, typed in a
  Google Doc, nothing runs. Communication is scored on its own (two optimal solutions were
  still rejected for "lack of communication"): talk while typing, dry-run one example by
  hand, name the edge cases first. Follow-ups stack up: bigger input, add deletion, more
  queries, does not fit in memory. Practice at least the `must/` files in a plain doc
  without compiling. BQ: 6–7 STAR stories with numbers (`~/Code/interview/bq/google/`).
  From the second batch (2026-11-14): statements are vague on purpose — clarify, restate,
  compare 2–3 approaches and dry-run before the optimal one; shortest path means BFS (a
  DFS answer was marked "not optimal"); give complexity per variable (`O(n + k + h)`);
  in-person onsites use a Chromebook with no scratch paper (ask for some).
- **Lessons from the last interviews:** basics decide it (binary-search bounds and the
  `lo == 0` / `lo == n` checks, smart pointers / `make_shared`); write the straightforward
  correct solution first, state its complexity, dry-run one small case before saying "done".
  From Google round 1: primality loops to `i * i <= n`; for "print every number up to n with
  property P", think sieve / precompute first, then generate the valid numbers digit by digit
  instead of testing each one.
- **Log** (newest last; one line per session: date, rows covered, problems to revisit; ref
  numbers in lines before 2026-11-13 are the old ones):
  - 2026-11-11: plan rebuilt for Google; three batches of Google reports mapped onto `select/`
    (weights below), follow-ups added to the mother files, recommended 09–29 written.
  - 2026-11-11: FastPrep list (359 problems with sighting counts) mapped: weights re-ranked,
    more follow-up functions in `select/`, recommended 30–43 written, Optional table extended.
  - 2026-11-11: LeetCode Google tag (30-day frequency, top 100) folded into the weights; tag
    problems added as follow-up functions in `select/`, recommended 44–46, Optional rows.
  - 2026-11-11: 1point3acres Google bank checked for gaps: more follow-up functions in
    `select/`, recommended 47–50, Optional rows (labels checked: L5+, MLE and research-loop
    reports moved to "Optional — not now").
  - 2026-11-11: plan reordered by topic (graphs, then interval / heap scheduling, then hash +
    prefix sums, trees, windows / search / stack, DP); evening session typed islands
    (`prep/num-islands.cpp`), then rotting oranges, course schedule, network delay, meeting rooms.
  - 2026-11-11: `company/google/ref/` renumbered into one priority list 01–129 (must 01–31,
    recommended 32–93, optional 94–129) mixing the reported problems with the prioritized
    LeetCode numbers; the `select/` families are added as lean `.cpp` files with a short header; the 1point3acres round
    above was merged back after a parallel edit had dropped it.
  - 2026-11-12: Google round 1 done (isPrime → right-truncatable "super" primes → print all up
    to n; solved with dp[i] = prime && dp[i / 10], O(n²) primality; better: √n trial division,
    sieve, or grow from 2 / 3 / 5 / 7 by appending digits). `select/` rebuilt as a lean
    mother-problem bank (variants are idea lines only) and 12 mother files added: primes,
    numbers by digits, pow, sort, Kadane, grid DP, diameter, difference array, call-stack
    simulation, shuffle, pairing backtracking, k equal subsets; 6 promoted from `optional/`.
    Cross-checked against NeetCode 150: 5 more core mothers and 4 optional ones (see plan
    step 0); the remaining NeetCode problems are follow-up idea lines. `company/google/ref/`
    passed through the same lean format and re-checked (all files compile and pass); round 1
    added as `must/00-round1-super-primes.cpp`.
  - 2026-11-13: 1point3acres notes (2026-08 → 11, with the official Q4 frequency list)
    integrated. `ref/` renumbered to 00–133 (must 00–35, recommended 36–98, optional
    99–133): new must 06 friend graph with timeline and 21 range duplicate check; URL
    router (27) and merge trees by name (31) moved up to must; new recommended 55 (weighted
    sum of distances, was optional 127), 56 n-th license plate, 57 subtree pair sum /
    product; union of interval lists coded in 98. Follow-up lines added in `select/` and
    the ref copies (ribbons, nested list from a string, ordered checkpoints, concurrency
    == X, min product path). L5+ / senior / FDE coding reports went to "Optional — not
    now"; SD and BQ notes went to `~/Code/interview/`.
  - 2026-11-14: second 1point3acres batch (38 onsite-heavy threads, 2026-05 → 11) merged.
    Numbers are now stable ids (no renumbering; new files take 134+). New recommended
    134 longest water-flow path, 135 houses and flowers, 136 ranks fixed by results, 137
    employee hierarchy, 138 max rectangle from points (the last four were idea rows
    before). Code added: good-number variant in 34, least total layover in 53. Plan A
    reordered (06 friend timeline up; 50, 134, 32, 10, 23, 53 added). Follow-up lines:
    max hops and reverse-time unfriend (06), most-used car (08), min CPUs (09), 0-1 BFS
    over broken nodes (03), inland lakes (01), level-order topo output (04),
    deleteDirectory (30), tokenizer (89). L5 / Staff / FDE rows went to "Optional — not now".
  - 2026-11-14: `company/google/plan/` created: 155 solutions copied from `ref/` (all but
    three duplicates of select files) and `select/` (19 technique files) and numbered in
    doing order (A 001–038, B 039–079, C 080–106, D 107–155); the A–D plan text moved to
    `company/google/plan/README.md`. `ref/` and `select/` stay the sources.
  - 2026-11-26: `company/archive/scientech/ref/` cut again by new-grad difficulty for the junior
    QD first round and restyled with the `cpp-live-interview-style` skill (must 01–07,
    recommended 08–23, optional 24–34; all 34 files compile and pass). Hanoi and
    `shared_ptr` moved up to must, bit ops up to recommended, varint series down to
    optional. Typed so far: LC 68, LC 75, `shared_ptr`, order book, SPSC (his `prep/`).

## What Google asks most (analysis, 2026-11-11)

Sources: the FastPrep list (359 problems, 554 sightings; topics tagged by keywords in each
summary, one problem can count for several topics, so the shares add up to more than 100%), the
earlier report batches, the LeetCode Google tag, and the 1point3acres Google bank (87 curated
questions with frequency labels + 411 reported coding problems, read 2026-11-11). 1point3acres
agrees: its only "very high" coding question is the meeting rooms family; then course
scheduling, islands, friend graph (union-find), top-k logs and trie autocomplete; its coding tags
rank array, hash map, DP, string, graph / DFS / tree, simulation, data structure, grid, heap.

| Rank | Topic | Share of FastPrep sightings | Typical reports |
|---|---|---|---|
| 1 | Graph traversal: BFS + union-find + topological sort | ~18% | broken-node shortest path, multi-source BFS, islands series, union-find, Kahn |
| 2 | Intervals / sweep line + heap scheduling | intervals 14%, heap 8% | car rental ×14, min chairs ×9, meeting rooms III, CPU scheduling, combined schedule |
| 3 | Hash counting + prefix sums | hash 16%, prefix 5% | equal-endpoint max subarray ×6, target remainder, top-k, group shifted |
| 4 | Trees (DFS / recursion) | ~11% | file system size ×6, min cut cost, boolean leaf flips, merge trees, validate tree |
| 5 | Design / simulation | ~7% | restaurant waitlist ×8, lockers, logger, AdService |
| 6 | Sliding window, binary search, stack parsing | ~5% each | at least k distinct ×9, calculator, nested function eval, weighted pick |
| 7 | DP, backtracking | DP 9%, backtracking 2% | mostly basic 1D / 2D DP (Kadane, LIS, knapsack); hard DP is rare |

1point3acres official 2026 Q4 summary (reports from 08-05 to 11-03, added 2026-11-13) — its
coding top list and where each one lives:

| Count | Problem | Where |
|---|---|---|
| ×8 | meeting rooms / interval scheduling variants | ref 08, 09, 10 |
| ×4 | number of islands | ref 01 |
| ×3 | course schedule / dependency variants | ref 04 |
| ×3 | friend graph with timeline | ref 06 |
| ×3 | range duplicate check, O(1) per query | ref 21 |
| ×2 | template variable expansion | ref 26 |
| ×2 | URL request handler router | ref 27 |
| ×2 | merge named tree nodes | ref 31 |

Seen once there: spreadsheet set / get with dependencies, calculator with parentheses
(ref 22), `itertools.tee`, LC 1116, swim in rising water (ref 38), min-product path
(ref 37 follow-up), lowest-bid auction, lockers (ref 52), highway toll, LC 1044 (ref 73),
an LC 4 variant (ref 99), Russian doll (ref 63), visible people (ref 25), tree distance sum
(ref 55). It confirms the ranking above: intervals first, then graphs (islands, topological
sort, union-find); the three new names (range duplicate check, template expansion, URL
router) are parsing / precompute problems where the candidate has to set the rules.

Second 1point3acres batch (38 threads, 2026-05 → 11, added 2026-11-14) — problems seen in
both batches or several times in this one:

| Count | Problem | Where |
|---|---|---|
| ×6 | LC 1101 friend timeline (+ unfriend, + max hops) | ref 06 |
| ×4 | car rental: fewest cars, car id per reservation | ref 08 |
| ×3 | boolean expression tree, flip each leaf | ref 50 |
| ×3 | longest water-flow path with momentum | ref 134 |
| ×3 | piano hand moves | ref 32 |
| ×3 | shift roster timeline | ref 10 |
| ×3 | template variable expansion | ref 26 |
| ×2 | good / wave numbers; ranks fixed by results; max rectangle from points | ref 34, 136, 138 |
| ×2 | houses and flowers; CPU scheduling; train / flight timetable | ref 135, 09, 53 |

It moves trees (expression tree, merge by name) and grid search with a richer state
(water flow, flowers) up, and confirms graphs + intervals as the two largest groups.

What follows from it:

1. Graphs and interval scheduling carry about half of the frequent reports. The single most
   frequent pattern is meeting rooms II (car rental ×14, chairs ×9).
2. Most problems wrap a basic algorithm in a real-life story (piano hand moves, waitlist, crop
   garden, water drops). The hard part is translating the story, not the algorithm; frequent
   Hard problems are rare.
3. Follow-ups are almost always asked and point the same ways: brute force → optimal
   (O(n^2) → O(n)), streaming input or dynamic updates, return the construction (path,
   assignment, indices), one more constraint (broken nodes, wrap past midnight, weights). The
   follow-ups of the mother files are worth more than new problems.
4. DP and backtracking weigh less than the LeetCode community suggests.
5. The LC tag leans to array / hash / two-pointer easy and medium problems (partly general
   popularity): basics are checked, but the reports are more specific.

Priority: graphs, interval / heap scheduling and hash + prefix sums carry the first 30 numbers of
`company/google/ref/`. Know the follow-up ideas of the ★★★ files `number-of-islands`,
`rotting-oranges`, `meeting-rooms-ii`, `subarray-sum-k` and `top-k-frequent` by heart.

## Part A — `select/` core by Google weight

> 2026-11-27: the default order is now company-neutral: `select/README.md`, Tier 1 (30 files,
> typed cold) and then Tier 2. This Google-weighted table applies only while a Google round
> is scheduled. Nine files it names were moved to `select/cpp/optional/` under the difficulty
> cap; their paths below are updated.

Weight = Google interview reports that reduce to the file's pattern or its follow-ups (2025–2026
onsite / phone lists plus the FastPrep list, `×n` = sightings), plus the LeetCode Google tag
ranked by 30-day frequency (2026-11-11 snapshot): a problem in the tag's top 30 counts as 3, one in
31–100 as 1. ★★★ = 6+, ★★ = 3–5, ★ = 1–2, — = none (kept for pattern coverage). "LC tag" lists
`problem number #rank`; SQL / JavaScript problems in the tag are ignored. The reports column
names the variants: each is a follow-up idea line in that file; a name in backticks is a
function in the Google copy of that file under `company/google/ref/`, and `ref 48` =
`company/google/ref/*/48-*`.

### ★★★

| File | Pattern | LC tag | Google reports |
|---|---|---|---|
| `select/cpp/05-stack/05-decode-string.cpp` | two stacks / recursion | — | LC 394 ×4, `{k}` decompression, nested list weight sum ×3 (`depthSum`, from a raw string), 1p3a decode ×3 |
| `select/cpp/11-intervals-greedy/02-meeting-rooms-ii.cpp` | sort + min-heap of ends; sweep | — | car rental assignment ×14 (`assignRooms`), min chairs ×9, LC 253 ×3, combined schedule ×4 and roster merge (ref 10), min CPUs ×2, cyclic rooms ×2, peak concurrency ×2, meeting rooms III ×4 (ref 09), smallest unoccupied chair (`smallestChair`, LC 1942), 1p3a Q4 list ×8 for the family, ranges where exactly X run |
| `select/cpp/01-arrays-hashing/02-subarray-sum-k.cpp` | prefix sum + hash map | 560 #28 | equal endpoints ×6 (ref 18, LC 3026), split after one removal ×3 (`canSplitAfterRemoval`), target remainder ×3, max ends score ×3 (ref 19), parity queries ×3 (ref 54), flight bookings ×2, rectangle coverage ×2 (`maxRectangleOverlap`), subarray with a given mean, LC 523, LC 525, LC 974 |
| `select/cpp/08-graphs/01-number-of-islands.cpp` | grid BFS flood fill | 200 #15, 419 #70 | LC 200 ×3, land added one by one ×3 (`numIslandsAfterAdds`), enclosed regions ×3, max area ×2, battleships, diagonal ×2, crop garden ×3 (ref 66), 1p3a Q4 list ×4 |
| `select/cpp/03-sliding-window/01-longest-substring-no-repeat.cpp` | variable window + counts | 3 #11, 904 #33 | shortest with at least k distinct ×9 (`shortestAtLeastKDistinct`), at most 2 distinct (LC 904), range duplicate check ×3 (ref 21, 1p3a Q4 list), exactly k distinct (LC 992) |
| `select/cpp/08-graphs/03-rotting-oranges.cpp` | multi-source BFS by layers | 2812 #64 (ref 39) | broken-node path ×4 and server BFS (ref 03), hop path ×3, land path ×3, one wall break (ref 07), return a book ×2, safest path (ref 39), count shortest paths / nodes on any shortest path / escape a pursuer (ref 03), walls and gates (LC 286), binary-matrix path (LC 1091) |
| `select/cpp/10-heap/02-top-k-frequent.cpp` | count map + size-k heap / sort | 347 #18 | top-k IPs ×3, LC 347 ×4, largest files ×2, talkative users ×2, stream (`TopKStream`), first / last k words ×2, next word ×3 (ref 51), most active users ×2 |
| `select/cpp/05-stack/02-basic-calculator-ii.cpp` | stack of signed terms | 772 #71, 3749 #73 (ref 23) | parentheses ×3 (`calculateWithParens`), nested calls ×2 (ref 23), variable expression ×2, RPN to infix ×2 (ref 85), evaluate RPN (LC 150) |
| `select/cpp/04-binary-search/01-first-last-position.cpp` | lower / upper bound | 34 #67, 69 #41, 278 #44, 528 #48 (ref 16) | my sqrt, prefix count ×2, prefix words ×2, point-in-range ×2 and Range Module (ref 46), weighted pick ×3 (ref 16), job scheduling DP + upper_bound (ref 88) |
| `select/cpp/04-binary-search/04-koko-bananas.cpp` | binary search on the answer | 410 #19, 875 #79 | bisecting square area ×3 (ref 65), minimax path, cutting ribbons ×2 (`maxRibbonLength`, float lengths as a follow-up), min workers for a target |
| `select/cpp/05-stack/03-daily-temperatures.cpp` | monotonic stack | 1944 #30, 739 #86 | visible people to the left ×3 (`countVisibleLeft`), temperature monitor sliding max (ref 87), next greater element (LC 496) |
| `select/cpp/01-arrays-hashing/03-group-anagrams.cpp` | hash map with a canonical key | 49 #39, 242 #26 | group shifted ×3, string bag, anagram subsequences |
| `select/cpp/08-graphs/02-course-schedule.cpp` | Kahn topological sort | 207 #75 | LC 207 ×3, 1p3a Q4 list ×3, smallest order ×4, merge subsequences ×3 (two sequences, intern phone), master sequence ×2, feature rollout naming the cycle ×2 (`findCycle`), unique reconstruction ×2 (LC 444), recipes (LC 2115) |
| `select/cpp/08-graphs/07-accounts-merge.cpp` | union-find | 547 #52 | find circle num, friend graph with timeline ×6 (ref 06: earliest all friends, + every pair within k hops, max hops, unfriend), secret (ref 40), point clusters ×2, dynamic friendship ×2, org hierarchy, min cable moves |
| `select/cpp/07-trees/01-level-order.cpp` | BFS by level | — | LC 102 ×2, right side view ×2, alternating-color roots ×4 and tree roots (ref 29), same color per depth |

### ★★

| File | Pattern | LC tag | Google reports |
|---|---|---|---|
| `select/cpp/13-dp/06-word-break.cpp` | DP over prefixes | — | LC 139 ×2, element-symbol spellings ×2, Morse decodings, decode ways (LC 91) |
| `select/cpp/07-trees/02-lca.cpp` | post-order / parent pointers | — | cheapest common ancestor, blood relation, lowest common manager of k ×2, delete nodes into a forest ×2 (`delNodes`), pedigree ×2 |
| `select/cpp/01-arrays-hashing/01-two-sum.cpp` | hash map of earlier values | 1 #1, 217 #59, 219 #60 | LC 1 ×2 |
| `select/cpp/02-two-pointers/01-three-sum.cpp` | sort + two pointers | 15 #9 | sum below target ×2 |
| `select/cpp/13-dp/11-best-time-stock.cpp` | running min, one pass | 121 #14 | max ends score (ref 19) |
| `select/cpp/01-arrays-hashing/04-longest-consecutive.cpp` | hash set, start of run | 128 #12 | — |
| `select/cpp/02-two-pointers/04-container-most-water.cpp` | two pointers, move the shorter | 11 #13 | — |
| `select/cpp/06-linked-list/03-list-cycle-ii.cpp` | Floyd cycle entrance | 287 #16 | find the duplicate |
| `select/cpp/06-linked-list/02-merge-two-lists.cpp` | dummy head | 2 #2, 21 #35 | add two numbers |
| `select/cpp/05-stack/01-valid-parentheses.cpp` | stack | 20 #25 | parentheses with deletions ×2 (Optional) |
| `select/cpp/10-heap/01-kth-largest.cpp` | heap / quickselect | 215 #77, 462 #5, 1046 #92 | median moves, insert + k-th largest |
| `select/cpp/16-bit-math-matrix/04-bit-ops.cpp` | bit tricks | 3644 #95 | — |
| `select/cpp/12-backtracking/03-combination-sum.cpp` | backtracking on sums | — | 1s and 2s summing to N ×4 |
| `select/cpp/12-backtracking/01-subsets.cpp` | backtracking / bitmask | 78 #97, 22 #90 | generate parenthesis, LC 90, subsequences are words, subsets with / without duplicates ×2 |
| `select/cpp/13-dp/03-longest-increasing-subsequence.cpp` | tails + lower_bound | 354 #98, 1048 #100 | envelopes ×3, longest str chain |
| `select/cpp/09-advanced-graphs/01-network-delay.cpp` | Dijkstra | 1514 #57, 3970 #31 | max probability, run-limited labels, flights ×3 and trains ×2 (ref 53, least total layover), direction violations ×3 (`minReversals`, 0-1 BFS), min-product path ×2 |
| `select/cpp/11-intervals-greedy/01-merge-intervals.cpp` | sort + merge | 56 #32, 759 #62 | employee free time, LC 56 ×2, roster merge (ref 10), meeting scheduler (LC 1229) |
| `select/cpp/15-trie/01-implement-trie.cpp` | trie | — | prefix words ×2, tokenizer, stream detector, URL router with `{param}` segments ×2 (ref 27, 1p3a Q4 list) |
| `select/cpp/optional/09-advanced-graphs/04-swim-rising-water.cpp` | Dijkstra on max cell (bottleneck) | — | LC 778, minimax path (`minimaxBinarySearch`), safest path (ref 39), min effort path (LC 1631) |
| `select/cpp/14-design/01-lru-cache.cpp` | hash map + linked list | — | LC 146 ×3, `setCapacity`, LRU ×3 (1p3a) |
| `select/cpp/10-heap/04-median-stream.cpp` | two heaps | — | LC 295, sliding window median ×2, trimmed averages ×5 (ref 45) |
| `select/cpp/16-bit-math-matrix/02-rotate-image.cpp` | transpose + reverse | — | rotate rect, is symmetric |
| `select/cpp/16-bit-math-matrix/08-count-primes.cpp` | trial division to √n, sieve | — | his round 1 (2026-11-12): isPrime → right-truncatable primes → print all up to n |
| `select/cpp/optional/16-bit-math-matrix/09-numbers-same-consecutive-differences.cpp` | build numbers digit by digit | — | round 1 last part (grow primes by appending digits), perfect wave / good number / zero-free counts (ref 34) |
| `select/cpp/11-intervals-greedy/09-car-pooling.cpp` | difference array / sweep line | — | flight bookings ×2, rectangle coverage ×2, peak concurrency ×2 |
| `select/cpp/optional/09-advanced-graphs/03-grid-obstacles-elimination.cpp` | BFS on (r, c, used) state | — | LC 1293 ×2, one wall break (ref 07) |
| `select/cpp/13-dp/07-partition-equal-subset-sum.cpp` | 0/1 knapsack | 416 #45 | electoral coalitions ×2, task reward in a time budget ×2 |
| `select/cpp/13-dp/15-unique-paths.cpp` | grid DP | — | rightward grid paths ×3 and checkpoints, also in a given order (ref 82), same-color squares (ref 81) |

### ★

| File | Pattern | LC tag | Google reports |
|---|---|---|---|
| `select/cpp/07-trees/03-validate-bst.cpp` | in-order bounds | — | implement a BST (`insertIntoBST`, `deleteNode`), subtree pair sum / product count (ref 57) |
| `select/cpp/14-design/05-insert-delete-getrandom.cpp` | vector + index map | — | FancySet with O(1) add / delete / getRandom |
| `select/cpp/08-graphs/05-clone-graph.cpp` | DFS + old → new map | — | clone an undirected graph (1p3a) |
| `select/cpp/11-intervals-greedy/05-jump-game.cpp` | greedy farthest reach | — | jump game (1p3a), jump game with profit (Optional) |
| `select/cpp/02-two-pointers/02-valid-palindrome.cpp` | two pointers, skip non-alphanumerics | — | valid palindrome (1p3a) |
| `select/cpp/12-backtracking/02-permutations.cpp` | backtracking with used flags | — | permutations II (1p3a) |
| `select/cpp/12-backtracking/04-word-search.cpp` | grid DFS with backtracking | — | word search (1p3a) |
| `select/cpp/16-bit-math-matrix/03-single-number.cpp` | XOR / voting | 136 #85, 169 #42 | majority element |
| `select/cpp/16-bit-math-matrix/01-spiral-matrix.cpp` | boundary walk | 54 #83 | — |
| `select/cpp/03-sliding-window/06-min-size-subarray-sum.cpp` | shrink while valid | 209 #76 | — |
| `select/cpp/13-dp/04-longest-common-subsequence.cpp` | 2D DP | 1143 #93 | common parent sequence |
| `select/cpp/07-trees/06-kth-smallest-bst.cpp` | order statistics | — | insert + k-th largest |
| `select/cpp/10-heap/05-k-closest-points.cpp` | size-k max-heap | — | k closest stars ×2 |
| `select/cpp/13-dp/01-house-robber.cpp` | 1D DP | 70 #49, 509 #56 | rob with houses |
| `select/cpp/14-design/03-hit-counter.cpp` | queue / ring buffer | — | five-minute hit counter ×2 |
| `select/cpp/14-design/06-time-map.cpp` | per-key history + floor search | — | interval membership (ref 46) |
| `select/cpp/05-stack/07-remove-k-digits.cpp` | monotonic stack, greedy | — | largest after removing |
| `select/cpp/11-intervals-greedy/04-interval-list-intersections.cpp` | two pointers on intervals | — | LC 986, union of two interval lists (`intervalUnion` in ref 98; K lists, external merge) |
| `select/cpp/02-two-pointers/10-sort-an-array.cpp` | merge sort, quicksort | 912 #63 | implement quicksort (1p3a) |
| `select/cpp/13-dp/16-maximum-subarray.cpp` | Kadane | 53 #40, 1911 #87 | — |
| `select/cpp/16-bit-math-matrix/10-pow-x-n.cpp` | exponentiation by squaring | 50 #36, 1922 #82 | — |
| `select/cpp/optional/05-stack/06-basic-calculator.cpp` | stack of (result, sign) per parenthesis | 772 #71 | calculator with parentheses ×3 (ref 22) |
| `select/cpp/05-stack/08-exclusive-time-of-functions.cpp` | simulate the call stack | — | nested function calls, recursive and explicit-stack versions ×2 (ref 23) |
| `select/cpp/optional/03-sliding-window/04-sliding-window-max.cpp` | monotonic deque | — | temperature monitor (ref 87) |
| `select/cpp/14-design/10-flatten-nested-iterator.cpp` | lazy iterator with a stack | — | merged photo iterator, level-order stream iterator (1p3a) |
| `select/cpp/14-design/12-shuffle-an-array.cpp` | Fisher–Yates | — | shuffle a deck (1p3a), weighted pick ×3 (ref 16) |
| `select/cpp/optional/12-backtracking/08-pair-up-no-rematch.cpp` | backtracking perfect matching | — | Amazon report; mahjong winning hand ×4 has the same shape; houses and flowers ×2 (ref 135) |
| `select/cpp/11-intervals-greedy/10-hand-of-straights.cpp` | greedy with an ordered count map | — | split into consecutive runs of five (1p3a), mahjong hand ×3 |
| `select/cpp/16-bit-math-matrix/11-multiply-strings.cpp` | big-number digit strings | — | add / subtract big numbers ×2 (1p3a) |
| `select/cpp/optional/13-dp/17-longest-increasing-path-matrix.cpp` | DFS + memo on a grid | — | water drop destinations ×3 (ref 69), non-increasing grid path, water-flow path with momentum ×3 (ref 134) |

### `select/cpp/optional/` files the LC tag ranks high

Open these after the ★★ rows: `04-binary-search/06-median-two-sorted-arrays` (LC 4, #3; 1p3a ×2),
`07-trees/09-serialize-tree` (1p3a), `08-graphs/09-parallel-courses-iii`, `14-design/08-lfu-cache` (1p3a),
`13-dp/09-longest-palindromic-substring` (LC 5, #7), `04-binary-search/05-split-array-largest-sum`
(LC 410, #19), `16-bit-math-matrix/07-string-to-integer-atoi` (LC 8, #34),
`10-heap/06-task-scheduler` (LC 621, #50),
`13-dp/05-edit-distance` (LC 72, #58), `01-arrays-hashing/07-first-missing-positive` (LC 41,
#68), `05-stack/04-largest-rectangle-histogram` (LC 84, #84).

### No Google signal yet (pattern coverage)

`select/cpp/01-arrays-hashing/05-product-except-self`; `select/cpp/02-two-pointers/05-merge-sorted-array`,
`06-move-zeroes`, `07-sort-colors`; `select/cpp/03-sliding-window/03-longest-repeating-replacement`,
`05-permutation-in-string`; `select/cpp/04-binary-search/02-search-rotated-array`,
`07-find-peak-element`; `select/cpp/06-linked-list/01-reverse-list`, `07-copy-random-list`;
`select/cpp/07-trees/04-build-tree-pre-in`, `11-diameter-of-binary-tree`;
`select/cpp/09-advanced-graphs/02-cheapest-flights-k-stops`;
`select/cpp/10-heap/03-merge-k-sorted-lists`; `select/cpp/11-intervals-greedy/03-non-overlapping-intervals`;
`select/cpp/optional/12-backtracking/09-partition-k-equal-subsets`; `select/cpp/13-dp/02-coin-change`;
`select/cpp/14-design/02-circular-queue`, `09-design-hashmap`; `select/cpp/05-stack/09-min-stack`;
`select/cpp/optional/08-graphs/04-word-ladder`.

## Part B — company sets

- [ByteDance / TikTok](company/bytedance/README.md) — files are numbered by evidence:
  type 01–10 (your round, then the most reported AI Infra questions) with follow-ups,
  then 32 for fuel-state search and 3D DP and 37 for interview-slot matching.
- Google: `company/google/README.md` (study list `ref/` 00–133 in must / recommended /
  optional, Optional reports table).
- [Cloudflare](company/cloudflare/README.md#onsite-go) — Go pairing in `ref/onsite-go/`.
  Start with 06, compare 02, then 03 and 04. Route cooldown 07 is optional.

## Part C — reference only

`select/cpp/optional/<topic>/` (harder or niche versions of each pattern) and `topic/` (the older
300-problem bank, reference solutions only). Open them only for a specific reported problem.
