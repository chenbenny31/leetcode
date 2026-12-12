# Moveworks (ServiceNow) — prep guide for agents

Read this before helping Siyue prep for Moveworks. It is the only md in this company
folder; don't add others (no per-problem notes). ServiceNow (the parent company since
2025) reports live here too.

2026-11-30 restructure: `ref/must/` holds every problem reported from a Moveworks
(01–10) or ServiceNow (11–23) interview, and nothing else; OA problems and the rest
moved to `_to_delete/`. All in Python (2026-11-30 rule: Python everywhere unless a
problem needs C++).

## What we know

- Full JD and current status: `~/Code/interview/jd/moveworks.md`.
- Role: Software Engineer Graduate (AI/ML) - Moveworks, a ServiceNow company. Mountain
  View, CA (1400 Terra Bella Ave), full time, posted 2026-10-26; graduation August 2027
  or earlier. General engineering track, then matched to one of five teams: GenAI Search
  Platform (retrieval, vector search, LLMs), Agentic System (LLM planning and multi-step
  tools), Agentic Harness & Quality (guardrails, runtime harness), Agentic Evaluation
  (metrics, synthetic data, benchmarks), Core Infrastructure (high-throughput low-latency
  ML pipelines, inference engines, vector databases). Minimum: ML / NLP / DSA basics,
  Python, C++ or Go, project or internship experience with LLMs, RAG or ML infra.
- 2026-11-20: he got an interview, at the same time as Cisco (`company/cisco/`). He
  prepares both sets together, so a session may mix the two folders.
- His own summary of 1point3acres and fastprep.io reports (2026-11-20):
  `~/Code/interview/coding/cisco_servicenow_moveworks_mianjing.md`. JD match, process,
  concept answers, OOD and system design:
  `~/Code/interview/coding/cisco_moveworks_round_notes.md`.
- Moveworks reports are almost all experienced hires (backend / full stack); one
  new-grad full-stack post (2023): LC 1258 with phrase synonyms as the follow-up, a React
  table (then transpose it), LC 3076, and a product-design round (components for a UI,
  not system design). Experienced-hire coding: Hangman (×6, 2024–2025), the
  lowest-proportion problem in three parts (×4, up to 2026-03), LC 68 (×4), citation
  parsing + merge intervals (×2, 2025-07), LC 3076 with `<u></u>` (phone screens 2026),
  Word Break (onsite 2026-09). System design shows up in almost every onsite.
- ServiceNow new-grad / intern reports: 2026 intern: phone screen LC 1249 in O(n), Java
  basics (abstract class vs interface, GC), onsite LRU, BQ (a project and its biggest
  challenge, a technical disagreement). Older new-grad / intern finals (2021–2022) were
  OOD-heavy and had no LeetCode: an elevator, a deck of cards (draw / print), OOP,
  design patterns. He codes these rounds in Python, so language questions may come in
  Python terms (Java-version trivia is out of scope). IC2 2026-11: SCCs ("trapped
  zones"). Phone screen 2025-12: LC 2697 with the count.
- 2026 Glassdoor reports (Feb, Apr, May; experienced hires): a 1-hour technical screen,
  then 2 coding rounds, 1–2 system design rounds and a behavioral round. Coding is
  described as string and hashing problems, one "similar to Word Break". One candidate
  was rejected after 5 test cases failed, so the code is run against tests: check the
  edge cases before saying done. System design: car rental (high-level design), AWS
  billing, a search system (round notes, section 5). Behavioral: the hardest project you
  solved. Prep-site lists (2025-12 to 2026-06) name the problems already in `ref/`:
  Hangman, LC 3076, citations, LC 68, synonyms ("text rewrite"), Jaccard similarity
  (`must/02` part 3; the token version is its follow-up 6) and guessing a secret word
  from match counts (`must/09`, added 2026-11-28).
- Language: Python (the JD lists Python, C++ and Go). Ask at the start of the round
  whether Python is fine.

## Folders

- `prep/` — his own hand-written solutions. Never create, edit or reformat files here.
- `ref/must/` — AI reference solutions, every reported problem, numbered in priority order
  (Moveworks first, then ServiceNow), all Python. `recommended/` and
  `optional/` are empty since 2026-11-30 (deleting the folders needs his permission).
- `_to_delete/` — files cut on 2026-11-28 to 11-30 (not reported for these companies,
  or OA only: balanced strings, LC 2366), plus the C++ versions written on 11-30
  morning; he decides whether to delete them.

## How to run a session

Same as `company/cisco/README.md`: one problem at a time in "Doing order", clarify list
in English first, then the reduction, a short derivation, T/S and the full code; "check" =
run his `prep/` file with `python3` and its tests, report only errors, never edit his file.

## Code conventions

Repo-wide style: `STYLE_PY.md` / `STYLE_CPP.md` at the repo root; where this section differs, they win.

The python-interview-style skill. Tests (2026-11-29): as many as it takes to cover every
`clarify:` point and branch, each the smallest input that shows it; only the base version
(part 1) is tested, later parts and follow-ups are code only. DFS / backtracking /
memo recursion is a nested `def dfs` (or `backtrack`) inside the entry function,
closing over the inputs and the result; only pure helpers (`find_root`, `merge_two`)
stay top-level.

## Must — every reported problem — `ref/must/`

The `prep/` column names his file (— = not written yet).

| # | File | Lang | Source | Difficulty | Core DS / algorithm | What it tests | `prep/` |
|---|---|---|---|---|---|---|---|
| 01 | `01-hangman-next-letter.py` | Py | Moveworks phone ×6, 2024–2025 (statement reconstructed) | Medium | filter fitting words + letter counts | what "fits" means; tie: more words, then more occurrences, then smaller letter | — |
| 02 | `02-lowest-proportion-strings.py` | Py | Moveworks HackerRank screen ×4, up to 2026-03, three parts | Medium | Counter; compute all → min → collect ties | tied-max total; ties kept; parts 2–3: Jaccard (code only) | — |
| 03 | `03-shortest-uncommon-substring.py` | Py | Moveworks new grad 2023 + phone screens 2026 (LC 3076) | Medium | substrings shortest first, `sub in` the others | shortest, then smallest; part 2 `<u></u>` (code only) | — |
| 04 | `04-text-justification.py` | Py | Moveworks ×4 (LC 68) | Hard | greedy packing, spread the spaces | extra spaces go left; last line and one-word lines left-justified | — |
| 05 | `05-citation-intervals.py` | Py | Moveworks onsite ×2, 2025-07 | Medium | `str.find` parse + merge intervals | invalid citations skipped; part 2 merge (code only) | — |
| 06 | `06-word-break.py` | Py | Moveworks onsite 2026-09 (LC 139); Glassdoor "similar to Word Break" | Medium | prefix DP over split points | cut the front word, recurse on the rest; memo or prefix DP | — |
| 07 | `07-word-break-ii.py` | Py | same onsite + LC tag (LC 140) | Hard | backtracking, memo on the start idx | return every sentence; memo the suffixes | — |
| 08 | `08-synonymous-sentences.py` | Py | Moveworks new grad 2023 + LC tag (LC 1258) | Medium | union-find + backtracking | transitive groups; sorted output | — |
| 09 | `09-guess-secret-word.py` | Py | Moveworks list 2025-12 (prep site), LC 843 shape | Medium | guess, keep candidates with the same match count | the secret always survives the filter | — |
| 10 | `10-replace-words.py` | Py | Moveworks report (LC 648) | Medium | set of roots, shortest prefix first | prefix, not substring; shortest root wins | — |
| 11 | `11-lru-cache.py` | Py | ServiceNow intern 2026 onsite, phone 2024 (LC 146) | Medium | hash map + doubly linked list | O(1) get / put, sentinels; `OrderedDict` as the follow-up | — |
| 12 | `12-min-remove-valid-parens.py` | Py | ServiceNow intern 2026 phone (LC 1249) | Medium | stack of open idxs | O(n); drop an unmatched `)` at once, leftover `(` at the end | — |
| 13 | `13-min-change-palindrome.py` | Py | ServiceNow phone 2025-12 (LC 2697 + the count) | Easy | two pointers, min of the pair | odd middle kept | — |
| 14 | `14-distinct-islands.py` | Py | ServiceNow 2025, asked iterative (LC 694) | Medium | BFS + set of sorted offsets | translation only; no recursion | — |
| 15 | `15-search-rotated-array.py` | Py | ServiceNow phone 2024 (LC 33) | Medium | binary search, one half is sorted | `<=` when lo == mid | — |
| 16 | `16-merge-k-sorted-lists.py` | Py | ServiceNow phone 2024 (LC 23) | Hard | min-heap of list heads | the idx breaks ties (nodes can't compare) | — |
| 17 | `17-unique-paths-ii.py` | Py | ServiceNow phone 2024 (LC 63) | Medium | grid DP | an obstacle zeroes its cell | — |
| 18 | `18-next-right-pointers.py` | Py | ServiceNow phone 2024 (LC 116) | Medium | walk a wired level, wire the one below | O(1) space; the link across two parents | — |
| 19 | `19-max-product-subarray.py` | Py | ServiceNow NLP intern 2024 (LC 152) | Medium | max and min product ending here | a negative swaps max and min | — |
| 20 | `20-subarray-sum-k.py` | Py | ServiceNow, experienced hires (LC 560) | Medium | prefix sum + count map | negatives rule out a window; add after the lookup | — |
| 21 | `21-group-anagrams.py` | Py | ServiceNow, experienced hires (LC 49) | Medium | map keyed by the sorted letters | empty strs group together | — |
| 22 | `22-meeting-rooms-ii.py` | Py | ServiceNow, experienced hires (LC 253) | Medium | sort by start + min-heap of ends | a room freed at t takes a start at t | — |
| 23 | `23-set-matrix-zeroes.py` | Py | ServiceNow, experienced hires (LC 73) | Medium | row 0 / column 0 as flags | O(1) space; save row 0 / column 0 first | — |

LC 68, LC 140 and LC 23 are above the NeetCode cap; they stay in `must/`
because they were reported (2026-11-30 request).

## Reported, idea only

| Problem | Source | Idea |
|---|---|---|
| Trapped zones: SCCs, then SCCs with an edge coming in and none going out | ServiceNow IC2 2026-11, Hard | Kosaraju (DFS finish order, DFS on the reversed graph) or Tarjan; condense, count in / out edges per component |
| Count valid words: length > 3, a vowel and a consonant, letters and digits only | ServiceNow intern panel 2023 | split on spaces with a char loop, check each token; O(1) space version walks two pointers over the original string |
| Binary tree boundary clockwise (LC 545); generate parentheses, iterative | ServiceNow 2025 | 545: left boundary, leaves, right boundary reversed; parens: a stack of (string, open, close) |
| Inorder traversal is a palindrome | ServiceNow 2024 | two iterators: a forward inorder stack and a reverse inorder stack, compare until they cross |
| Regions cut by slashes (LC 959) | ServiceNow 2024 | split each cell into 4 triangles, union-find, count components |
| Max subarray sum with one deletion (LC 1186) | ServiceNow IC3 2026-11 | two DPs: best ending at i with no deletion, with one deletion |
| BFS shortest path through an interface (`isDestination()`, `getAvailableNextSteps()`) | ServiceNow 2021 | plain BFS with a visited set; the graph is only reachable through the calls |

## LeetCode company tags (more than six months)

Pasted 2026-11-20, in LeetCode's order. One new file came out of them
(`ref/must/14`); 2291, 1963 and 2116 became follow-up lines in `select/`. `ref/`
paths are inside this folder, the rest from the repo root.

### Moveworks

| LC | Problem | Where it lives |
|---|---|---|
| 1258 | Synonymous Sentences | `ref/must/08-synonymous-sentences.py` |
| 140 | Word Break II | `ref/must/07-word-break-ii.py` |
| 3076 | Shortest Uncommon Substring in an Array | `ref/must/03-shortest-uncommon-substring.py` |
| 56 | Merge Intervals | `select/cpp/11-intervals-greedy/01-merge-intervals.cpp` (citation variant: `ref/must/05`) |
| 2366 | Minimum Replacements to Sort the Array | OA problem, cut 2026-11-30 (`_to_delete/`) |

### ServiceNow

| LC | Problem | Where it lives |
|---|---|---|
| 1 | Two Sum | `select/cpp/01-arrays-hashing/01-two-sum.cpp` |
| 3 | Longest Substring Without Repeating Characters | `select/cpp/03-sliding-window/01-longest-substring-no-repeat.cpp` |
| 5 | Longest Palindromic Substring | `select/cpp/optional/13-dp/09-longest-palindromic-substring.cpp` |
| 11 | Container With Most Water | `select/cpp/02-two-pointers/04-container-most-water.cpp` |
| 20 | Valid Parentheses | `select/cpp/05-stack/01-valid-parentheses.cpp` |
| 22 | Generate Parentheses | `topic/stack/22_generate-parentheses.cpp` (his own drill; iterative version: idea table) |
| 42 | Trapping Rain Water | `select/cpp/optional/02-two-pointers/03-trapping-rain-water.cpp` |
| 53 | Maximum Subarray | `select/cpp/13-dp/16-maximum-subarray.cpp` |
| 56 | Merge Intervals | `select/cpp/11-intervals-greedy/01-merge-intervals.cpp` |
| 146 | LRU Cache | `ref/must/11-lru-cache.py` |
| 179 | Largest Number | `topic/hard/ref/179_largest-number.cpp` |
| 200 | Number of Islands | `select/cpp/08-graphs/01-number-of-islands.cpp` |
| 206 | Reverse Linked List | `select/cpp/06-linked-list/01-reverse-list.cpp` |
| 1944 | Number of Visible People in a Queue | `topic/monotonic-sweep/ref/1944_people-seen-queue.cpp` |
| 417 | Pacific Atlantic Water Flow | `topic/graphs/ref/417_pacific-atlantic.cpp` |
| 735 | Asteroid Collision | `topic/stack/ref/735_asteroid-collision.cpp` |
| 443 | String Compression | `topic/parser/ref/443_string-compression.cpp` |
| 41 | First Missing Positive | `select/cpp/optional/01-arrays-hashing/07-first-missing-positive.cpp` |
| 199 | Binary Tree Right Side View | `topic/trees/ref/199_right-side-view.cpp` |
| 239 | Sliding Window Maximum | `select/cpp/optional/03-sliding-window/04-sliding-window-max.cpp` |
| 694 | Number of Distinct Islands | `ref/must/14-distinct-islands.py` |
| 31 | Next Permutation | `topic/two-pointers/ref/31_next-permutation.cpp` |
| 322 | Coin Change | `select/cpp/13-dp/02-coin-change.cpp` |
| 2291 | Maximum Profit From Trading Stocks | follow-up line in `select/cpp/13-dp/07-partition-equal-subset-sum.cpp` |
| 1963 | Minimum Number of Swaps to Make the String Balanced | follow-up line in `select/cpp/optional/11-intervals-greedy/08-valid-parenthesis-string.cpp` |
| 2116 | Check if a Parentheses String Can Be Valid | follow-up line in `select/cpp/optional/11-intervals-greedy/08-valid-parenthesis-string.cpp` |
| 347 | Top K Frequent Elements | `select/cpp/10-heap/02-top-k-frequent.cpp` |
| 424 | Longest Repeating Character Replacement | `select/cpp/03-sliding-window/03-longest-repeating-replacement.cpp` |
| 213 | House Robber II | `topic/dp/ref/213_house-robber-ii.cpp` |
| 45 | Jump Game II | `topic/greedy-intervals/ref/45_jump-game-ii.cpp` |
| 162 | Find Peak Element | `select/cpp/04-binary-search/07-find-peak-element.cpp` |
| 992 | Subarrays with K Different Integers | `topic/hard/ref/992_subarrays-k-different-integers.cpp` |
| 151 | Reverse Words in a String | `topic/parser/ref/151_reverse-words.cpp` |
| 540 | Single Element in a Sorted Array | `topic/binary-search/ref/540_single-element-sorted.cpp` |
| 994 | Rotting Oranges | `select/cpp/08-graphs/03-rotting-oranges.cpp` |
| 21 | Merge Two Sorted Lists | `select/cpp/06-linked-list/02-merge-two-lists.cpp` |
| 122 | Best Time to Buy and Sell Stock II | `topic/dp/ref/122_stock-ii.cpp` |
| 560 | Subarray Sum Equals K | `ref/must/20-subarray-sum-k.py` |
| 17 | Letter Combinations of a Phone Number | `topic/backtracking/ref/17_phone-letters.cpp` |
| 1143 | Longest Common Subsequence | `select/cpp/13-dp/04-longest-common-subsequence.cpp` |
| 503 | Next Greater Element II | `topic/stack/ref/503_next-greater-ii.cpp` |
| 127 | Word Ladder | `select/cpp/optional/08-graphs/04-word-ladder.cpp` |
| 71 | Simplify Path | `topic/conditional/ref/71_simplify-path.cpp` |
| 904 | Fruit Into Baskets | `topic/sliding-window/ref/904_fruit-into-baskets.cpp` |
| 39 | Combination Sum | `select/cpp/12-backtracking/03-combination-sum.cpp` |
| 1192 | Critical Connections in a Network | `topic/optional/ref/1192_critical-connections.cpp` |
| 75 | Sort Colors | `select/cpp/02-two-pointers/07-sort-colors.cpp` |
| 238 | Product of Array Except Self | `select/cpp/01-arrays-hashing/05-product-except-self.cpp` |

## Doing order

Time each problem: 15 minutes, 25 for the Hard ones.

1. Moveworks, most reported first: `01` Hangman, `02` lowest proportion, `03` LC 3076,
   `04` LC 68, `05` citations.
2. `06` Word Break, `07` Word Break II, `08` LC 1258, `09` guess the word, `10` LC 648.
3. ServiceNow, new grad / intern first: `11` LRU, `12` LC 1249, `13` LC 2697, `14` LC 694,
   then `15`–`23`.
4. OOD (elevator, deck of cards) and system design in the round notes; then the idea
   table and the LeetCode tag tables.

`~/Code/interview/coding/python_idioms.md` once first (15 minutes).

Sources: his 1point3acres / fastprep.io summary (above); smartrecruiters / zapply.jobs
posting (2026-10-26); prachub.com Moveworks pages; interviewquery.com and dataford.io
Moveworks guides; interviewsolver.com LeetCode tag; lodely.com question list;
Glassdoor Moveworks SWE reviews (Feb, Apr, May 2026).
