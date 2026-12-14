# select — topic-organized mother problems

86 core problems (母题) in 16 topic folders, plus 63 harder or niche ones in `optional/<topic>/`. A core file holds one mother problem and nothing else, written as terse one-line notes: the header (title, the problem in 1–2 lines, then `// clarify:` with one point per line), above each solution `// core idea:` in one line and `// T: O(..), S: O(..)` (explained only when unusual, e.g. n * n!), 2–4 hand-made tests printing `label PASS/FAIL`, and a closing `// follow-up:` block where every variant is one line `<variant> -> <idea>`; a snippet, if it is clearer than words, sits in a `/* */` block after it. A file has more than one solution only when the mother problem itself has several standard named techniques (each labelled `// solution k: <name>; <when to use>`) (top-k: heap / buckets / quickselect; course schedule: Kahn / three-color DFS; islands: flood fill / union-find; LIS: O(n²) / tails; sort: merge / quick; primes: trial division / sieve). Code for company-reported variants lives in `company/<company>/ref/`, not here. Exception (2026-12-09 request): the `py/` files also carry a `follow-up N` section with code, no tests, for each follow-up worth typing once (LC 235 for the LCA file, LC 23 for merge two lists, ...); the follow-up lines stay as the index, and lines without a section are ideas only. The topic list was checked against NeetCode 150 (2026-11-12): every one of its patterns has a mother file here (core or `optional/`) or a follow-up idea line. Tiers, order and caps are in **How to use** below. Inside a topic, files are numbered by priority (01 = do first; numbers are shared with `optional/`).

Two languages, same file names: `cpp/<topic>/NN-slug.cpp` and `py/{must,extend}/<topic>/NN-slug.py`. Every path in this README is relative to `cpp/`. In Python, `py/must/` holds the 30 Tier 1 files and `py/extend/` every other problem, core and optional together (2026-12-11). Python is the default; C++ stays for problems that need it. Run: `python3 F.py`, or `g++ -std=c++17 -Wall -Wextra -fsanitize=address,undefined F.cpp && ./a.out`.

Tags = companies whose reports included the same LeetCode problem (historical; those company folders are gone).

Code style for every file here: `STYLE_PY.md` / `STYLE_CPP.md` at the repo root (they win
where this README describes the format differently).

## How to use (2026-11-27: lower intensity, company-neutral, bounded)

| Tier | What | How | Budget |
|---|---|---|---|
| 1 | the 30 files in the table below, in Python (`py/must/`) | type cold, timer on, 15 minutes each, then diff against the file | about 8 hours in total; redo a file only if it took over 15 minutes |
| 2 | the other 56 core files | read the header, the core idea and the follow-ups; type one only if its pattern felt shaky in Tier 1 | 5 minutes each |
| optional | `cpp/optional/<topic>/` | open a file only when a target company reported that problem | — |

- **Difficulty cap.** Core holds LeetCode Easy / Medium at NeetCode level: one standard pattern, typed in 15 minutes. Two files that are Hard by label stay because each is a 15-line heap pattern asked everywhere (LC 23, LC 295). Other Hard problems and company-specific ones live in `optional/` (nine core files moved there on 2026-11-27: LC 239, 224, 127, 1293, 778, 329, 698, 967 and pair-up-no-rematch).
- **Size cap.** Tier 1 has at most 30 files and core at most 90. To add one, move a colder one to `optional/`. A new core file needs a real interview or two reports behind it.
- **Company-neutral order.** Company weights (for example `STUDY_ORDER.md` Part A for Google) only reorder Tier 2 for that company's rounds.
- **In the round.** Three steps before coding: repeat the problem back, settle the output with one minimal example, state the approach in one sentence. When a test fails, print got and want before changing the solution. Full notes: `~/Code/interview/LESSONS.md`. Say the three steps out loud on every Tier 1 drill.

### Tier 1 (doing order)

| # | File | Pattern |
|---|---|---|
| 01 | `08-graphs/10-graph-reachability.cpp` | hash-map adjacency list + DFS from start |
| 02 | `01-arrays-hashing/01-two-sum.cpp` | hash map of earlier values |
| 03 | `01-arrays-hashing/03-group-anagrams.cpp` | hash map with sorted / count key |
| 04 | `01-arrays-hashing/02-subarray-sum-k.cpp` | prefix sum + hash map count |
| 05 | `02-two-pointers/02-valid-palindrome.cpp` | two pointers from both ends |
| 06 | `02-two-pointers/01-three-sum.cpp` | sort + fix one + two pointers |
| 07 | `03-sliding-window/01-longest-substring-no-repeat.cpp` | variable window |
| 08 | `05-stack/01-valid-parentheses.cpp` | stack of open brackets |
| 09 | `05-stack/03-daily-temperatures.cpp` | monotonic stack |
| 10 | `04-binary-search/01-first-last-position.cpp` | lower-bound template |
| 11 | `04-binary-search/02-search-rotated-array.cpp` | binary search, pick the sorted half |
| 12 | `06-linked-list/01-reverse-list.cpp` | in-place pointer reversal |
| 13 | `06-linked-list/02-merge-two-lists.cpp` | dummy head + tail pointer |
| 14 | `07-trees/01-level-order.cpp` | BFS by level size |
| 15 | `07-trees/03-validate-bst.cpp` | DFS with (lo, hi) bounds |
| 16 | `07-trees/02-lca.cpp` | post-order return of found nodes |
| 17 | `08-graphs/01-number-of-islands.cpp` | grid BFS flood fill |
| 18 | `08-graphs/03-rotting-oranges.cpp` | multi-source BFS by layers |
| 19 | `08-graphs/02-course-schedule.cpp` | topological sort (Kahn) |
| 20 | `10-heap/02-top-k-frequent.cpp` | count map + size-k min-heap |
| 21 | `10-heap/01-kth-largest.cpp` | size-k min-heap |
| 22 | `11-intervals-greedy/01-merge-intervals.cpp` | sort by start, extend last interval |
| 23 | `11-intervals-greedy/02-meeting-rooms-ii.cpp` | sort by start + min-heap of ends |
| 24 | `14-design/01-lru-cache.cpp` | doubly linked list + hash map |
| 25 | `13-dp/01-house-robber.cpp` | 1D DP, take or skip |
| 26 | `13-dp/02-coin-change.cpp` | unbounded knapsack DP |
| 27 | `13-dp/16-maximum-subarray.cpp` | Kadane |
| 28 | `12-backtracking/01-subsets.cpp` | backtracking, record every node |
| 29 | `12-backtracking/02-permutations.cpp` | backtracking with used[] array |
| 30 | `15-trie/01-implement-trie.cpp` | trie with 26 child pointers |

## 01-arrays-hashing

Hash map / set as the index; prefix sums counted in a map; index-as-hash for O(1) space.

| # | File | LC | Difficulty | Pattern | Tags |
|---|---|---|---|---|---|
| 01 | `01-two-sum.cpp` | 1 | Easy | hash map of earlier values | Apple |
| 02 | `02-subarray-sum-k.cpp` | 560 | Medium | prefix sum + hash map count | Apple, ByteDance |
| 03 | `03-group-anagrams.cpp` | 49 | Medium | hash map with sorted / count key | Amazon, Apple, ByteDance |
| 04 | `04-longest-consecutive.cpp` | 128 | Medium | hash set, count from run heads | Amazon |
| 05 | `05-product-except-self.cpp` | 238 | Medium | prefix * suffix products, no division | — |
| 06 | `optional/01-arrays-hashing/06-valid-sudoku.cpp` | 36 | Medium | seen flags per row, column, box | Apple |
| 07 | `optional/01-arrays-hashing/07-first-missing-positive.cpp` | 41 | Hard | cyclic sort, index as hash | Apple |
| 08 | `optional/01-arrays-hashing/08-find-first-occurrence.cpp` | 28 | Easy | string matching: rolling hash + KMP | — |

Apple variants (no separate file): highway toll, flaky tests, lonely numbers -> hash grouping as in 03 group-anagrams.

## 02-two-pointers

Sorted input or two ends: move the pointer whose side cannot improve; write pointer for in-place.

| # | File | LC | Difficulty | Pattern | Tags |
|---|---|---|---|---|---|
| 01 | `01-three-sum.cpp` | 15 | Medium | sort + fix one + two pointers | Apple |
| 02 | `02-valid-palindrome.cpp` | 125 | Easy | two pointers from both ends | Apple |
| 03 | `optional/02-two-pointers/03-trapping-rain-water.cpp` | 42 | Hard | two pointers with running side maxes | Amazon, ByteDance, Snowflake |
| 04 | `04-container-most-water.cpp` | 11 | Medium | two pointers, move shorter side | — |
| 05 | `05-merge-sorted-array.cpp` | 88 | Easy | two pointers filling from the back | Amazon |
| 06 | `06-move-zeroes.cpp` | 283 | Easy | read/write pointers, swap forward | Apple |
| 07 | `07-sort-colors.cpp` | 75 | Medium | Dutch national flag 3-way partition | — |
| 08 | `optional/02-two-pointers/08-rotate-array.cpp` | 189 | Medium | three reversals | Apple |
| 09 | `optional/02-two-pointers/09-compare-versions.cpp` | 165 | Medium | two pointers, parse revisions | Apple |
| 10 | `10-sort-an-array.cpp` | 912 | Medium | merge sort + quicksort (random pivot) | Google |

Apple variants: palindrome score -> 02 valid-palindrome; string compression -> 06 move-zeroes (read/write pointers).

## 03-sliding-window

Grow right, shrink left while invalid, update the answer on a valid window; deque for window max.

| # | File | LC | Difficulty | Pattern | Tags |
|---|---|---|---|---|---|
| 01 | `01-longest-substring-no-repeat.cpp` | 3 | Medium | variable window, jump past last index | Amazon, Apple, ByteDance |
| 02 | `optional/03-sliding-window/02-min-window-substring.cpp` | 76 | Hard | variable window, need counts + missing | ByteDance |
| 03 | `03-longest-repeating-replacement.cpp` | 424 | Medium | variable window, len - maxFreq <= k | ByteDance |
| 04 | `optional/03-sliding-window/04-sliding-window-max.cpp` | 239 | Hard | monotonic decreasing deque | ByteDance |
| 05 | `05-permutation-in-string.cpp` | 567 | Medium | fixed window of letter counts | ByteDance |
| 06 | `06-min-size-subarray-sum.cpp` | 209 | Medium | variable window, shrink while valid | Apple |

Apple variants: subarray product < k (LC 713) -> 06 min-size-subarray-sum; canary rollback -> 14-design hit-counter window.

## 04-binary-search

One template: lower bound (`lo < hi`, `hi = mid` / `lo = mid + 1`); search on the answer when feasibility is monotonic.

| # | File | LC | Difficulty | Pattern | Tags |
|---|---|---|---|---|---|
| 01 | `01-first-last-position.cpp` | 34 | Medium | lower-bound template, twice | Apple, Snowflake |
| 02 | `02-search-rotated-array.cpp` | 33 | Medium | binary search, pick the sorted half | ByteDance |
| 03 | `optional/04-binary-search/03-rotated-array-min.cpp` | 153 | Medium | binary search against right end | Snowflake |
| 04 | `04-koko-bananas.cpp` | 875 | Medium | binary search on the answer | Snowflake |
| 05 | `optional/04-binary-search/05-split-array-largest-sum.cpp` | 410 | Hard | binary search on answer + greedy check | Apple |
| 06 | `optional/04-binary-search/06-median-two-sorted-arrays.cpp` | 4 | Hard | kth smallest, drop k/2 per step | ByteDance |
| 07 | `07-find-peak-element.cpp` | 162 | Medium | binary search on the slope | ByteDance |

Apple variants: last good version / first bad version (LC 278, reported) -> 01 first-last-position lower-bound template on a boolean predicate; test sharding -> 05 split-array.

## 05-stack

Matching with a stack; monotonic stack for next greater / smaller; save state at '(' or '['.

| # | File | LC | Difficulty | Pattern | Tags |
|---|---|---|---|---|---|
| 01 | `01-valid-parentheses.cpp` | 20 | Easy | stack of open brackets | Amazon, ByteDance, Snowflake |
| 02 | `02-basic-calculator-ii.cpp` | 227 | Medium | stack of signed terms | Apple, ByteDance, Snowflake |
| 03 | `03-daily-temperatures.cpp` | 739 | Medium | monotonic decreasing stack | — |
| 04 | `optional/05-stack/04-largest-rectangle-histogram.cpp` | 84 | Hard | monotonic increasing stack, sentinel | ByteDance |
| 05 | `05-decode-string.cpp` | 394 | Medium | two stacks saved at '[' | ByteDance |
| 06 | `optional/05-stack/06-basic-calculator.cpp` | 224 | Hard | stack of (result, sign) per paren | Apple, ByteDance, Snowflake |
| 07 | `07-remove-k-digits.cpp` | 402 | Medium | greedy monotonic increasing stack | ByteDance |
| 08 | `08-exclusive-time-of-functions.cpp` | 636 | Medium | simulate the call stack | Google |
| 09 | `09-min-stack.cpp` | 155 | Medium | stack of (value, min so far) | — |

Apple variants: parse Lisp expression (LC 736) -> 06 basic-calculator (save state per paren, recurse).

## 06-linked-list

Dummy head, fast/slow pointers, in-place reversal; draw the pointers before rewiring.

| # | File | LC | Difficulty | Pattern | Tags |
|---|---|---|---|---|---|
| 01 | `01-reverse-list.cpp` | 206 | Easy | in-place pointer reversal | Apple |
| 02 | `02-merge-two-lists.cpp` | 21 | Easy | dummy head + tail pointer | — |
| 03 | `03-list-cycle-ii.cpp` | 142 | Medium | Floyd fast/slow pointers | — |
| 04 | `optional/06-linked-list/04-reorder-list.cpp` | 143 | Medium | middle, reverse second half, merge | Apple |
| 05 | `optional/06-linked-list/05-reverse-k-group.cpp` | 25 | Hard | count, reverse group by group | ByteDance |
| 06 | `optional/06-linked-list/06-sort-list.cpp` | 148 | Medium | linked-list merge sort | ByteDance |
| 07 | `07-copy-random-list.cpp` | 138 | Medium | old-to-new node hash map | Snowflake |

## 07-trees

Decide what dfs returns vs. what updates the global answer; level BFS with `sz = q.size()`.

| # | File | LC | Difficulty | Pattern | Tags |
|---|---|---|---|---|---|
| 01 | `01-level-order.cpp` | 102 | Medium | BFS by level size | — |
| 02 | `02-lca.cpp` | 236 | Medium | post-order return of found nodes | Apple |
| 03 | `03-validate-bst.cpp` | 98 | Medium | DFS with (lo, hi) bounds | — |
| 04 | `04-build-tree-pre-in.cpp` | 105 | Medium | recursion with inorder index map | Apple, ByteDance |
| 05 | `optional/07-trees/05-max-path-sum.cpp` | 124 | Hard | post-order gain + global best | ByteDance |
| 06 | `06-kth-smallest-bst.cpp` | 230 | Medium | iterative inorder, stop early | Apple |
| 07 | `optional/07-trees/07-path-sum-iii.cpp` | 437 | Medium | prefix sums on root path, backtracking | — |
| 08 | `optional/07-trees/08-nodes-distance-k.cpp` | 863 | Medium | tree to graph, then BFS | — |
| 09 | `optional/07-trees/09-serialize-tree.cpp` | 297 | Hard | preorder with null markers | — |
| 10 | `optional/07-trees/10-vertical-order-traversal.cpp` | 987 | Hard | collect (col, row, val), sort, group | Amazon |
| 11 | `11-diameter-of-binary-tree.cpp` | 543 | Easy | post-order returns height, answer at each node | — |

Apple variants: LCA with parent pointers (LC 1650) -> 02 lca / list intersection; construct from pre + post (LC 889) -> 04 build-tree-pre-in; BST greater sum (LC 1038) -> 06 kth-smallest-bst (reverse inorder).

## 08-graphs

BFS (mark on push) for shortest steps, Kahn for order and cycles, union-find for components.

| # | File | LC | Difficulty | Pattern | Tags |
|---|---|---|---|---|---|
| 01 | `01-number-of-islands.cpp` | 200 | Medium | grid BFS flood fill | Amazon, Apple, ByteDance |
| 02 | `02-course-schedule.cpp` | 207 | Medium | topological sort (Kahn's BFS), LC 210 order | Apple, ByteDance, Snowflake |
| 03 | `03-rotting-oranges.cpp` | 994 | Medium | multi-source BFS by layers | Amazon, ByteDance |
| 04 | `optional/08-graphs/04-word-ladder.cpp` | 127 | Hard | BFS shortest path on implicit graph | Apple, ByteDance |
| 05 | `05-clone-graph.cpp` | 133 | Medium | BFS with old -> new hash map | ByteDance |
| 06 | `optional/08-graphs/06-is-bipartite.cpp` | 785 | Medium | BFS 2-coloring | Apple, Snowflake |
| 07 | `07-accounts-merge.cpp` | 721 | Medium | union-find over shared keys | ByteDance |
| 08 | `optional/08-graphs/08-alien-dictionary.cpp` | 269 | Hard | build edges + Kahn's topological sort | ByteDance |
| 09 | `optional/08-graphs/09-parallel-courses-iii.cpp` | 2050 | Hard | topological order + DAG longest path | Amazon, Apple, Snowflake |
| 10 | `10-graph-reachability.cpp` | — | Easy | hash-map adjacency list + DFS from start | — |

Apple variants: affected targets (reverse graph BFS), parallel build -> 02 course-schedule / 09 parallel-courses-iii; unit conversion (LC 3535) -> 09-advanced-graphs evaluate-division.

## 09-advanced-graphs

Weighted shortest path (Dijkstra / Bellman-Ford), BFS on augmented state, MST.

| # | File | LC | Difficulty | Pattern | Tags |
|---|---|---|---|---|---|
| 01 | `01-network-delay.cpp` | 743 | Medium | Dijkstra with min-heap | — |
| 02 | `02-cheapest-flights-k-stops.cpp` | 787 | Medium | Bellman-Ford, k+1 rounds with copy | Apple |
| 03 | `optional/09-advanced-graphs/03-grid-obstacles-elimination.cpp` | 1293 | Hard | BFS on (r, c, k) state | — |
| 04 | `optional/09-advanced-graphs/04-swim-rising-water.cpp` | 778 | Hard | Dijkstra on max elevation (bottleneck) | ByteDance |
| 05 | `optional/09-advanced-graphs/05-evaluate-division.cpp` | 399 | Medium | weighted graph DFS, multiply along path | Apple |
| 06 | `optional/09-advanced-graphs/06-min-cost-connect-points.cpp` | 1584 | Medium | MST, Prim O(n^2) | — |
| 07 | `optional/09-advanced-graphs/07-reconstruct-itinerary.cpp` | 332 | Hard | Eulerian path (Hierholzer) | — |

## 10-heap

Size-k heap for top-k (min-heap keeps the largest); two heaps for the median; event simulation.

| # | File | LC | Difficulty | Pattern | Tags |
|---|---|---|---|---|---|
| 01 | `01-kth-largest.cpp` | 215 | Medium | size-k min-heap; randomized 3-way quickselect | ByteDance |
| 02 | `02-top-k-frequent.cpp` | 347 | Medium | count map + size-k min-heap / buckets | Amazon, Apple, ByteDance, Snowflake |
| 03 | `03-merge-k-sorted-lists.cpp` | 23 | Hard | min-heap of current list heads | Amazon, Apple, ByteDance |
| 04 | `04-median-stream.cpp` | 295 | Hard | two heaps: lower max-heap, upper min-heap | Amazon, Apple, Snowflake |
| 05 | `05-k-closest-points.cpp` | 973 | Medium | size-k max-heap on squared distance | — |
| 06 | `optional/10-heap/06-task-scheduler.cpp` | 621 | Medium | max-heap cycles of n+1; counting formula | Apple |
| 07 | `optional/10-heap/07-reorganize-string.cpp` | 767 | Medium | max-heap greedy, place two at a time | Amazon |
| 08 | `optional/10-heap/08-single-threaded-cpu.cpp` | 1834 | Medium | sort by arrival + min-heap simulation | Apple |
| 09 | `optional/10-heap/09-first-fit-scheduler.cpp` | — | Medium | event simulation + global min-heap of end times | Apple, ByteDance |
| 10 | `optional/10-heap/10-min-cost-hire-k-workers.cpp` | 857 | Hard | sort by wage/quality ratio + max-heap | Apple |

Apple variants: meeting rooms III (LC 2402), process tasks using servers (LC 1882) -> 08 single-threaded-cpu / 09 first-fit-scheduler (two heaps, event loop); last stone weight (LC 1046) -> plain max-heap.

## 11-intervals-greedy

Sort by start to merge, by end to keep the most; a min-heap of ends counts overlaps.

| # | File | LC | Difficulty | Pattern | Tags |
|---|---|---|---|---|---|
| 01 | `01-merge-intervals.cpp` | 56 | Medium | sort by start, extend last interval | Amazon, Apple, ByteDance, Snowflake |
| 02 | `02-meeting-rooms-ii.cpp` | 253 | Medium | sort by start + min-heap of ends | Amazon, ByteDance, Snowflake |
| 03 | `03-non-overlapping-intervals.cpp` | 435 | Medium | greedy: sort by end, keep earliest end | ByteDance |
| 04 | `04-interval-list-intersections.cpp` | 986 | Medium | two pointers, advance earlier-ending interval | ByteDance |
| 05 | `05-jump-game.cpp` | 55 | Medium | greedy farthest reach; LC 45 BFS layers | ByteDance |
| 06 | `optional/11-intervals-greedy/06-partition-labels.cpp` | 763 | Medium | last occurrence + greedy cut | Apple |
| 07 | `optional/11-intervals-greedy/07-gas-station.cpp` | 134 | Medium | one pass, reset start on negative tank | — |
| 08 | `optional/11-intervals-greedy/08-valid-parenthesis-string.cpp` | 678 | Medium | greedy range [lo, hi] of open counts | Apple |
| 09 | `09-car-pooling.cpp` | 1094 | Medium | difference array / sweep line | Google |
| 10 | `10-hand-of-straights.cpp` | 846 | Medium | greedy from the smallest with an ordered count map | Google |

Apple variants: maximum swap (LC 670) -> 06 partition-labels (last occurrence index).

## 12-backtracking

choose -> recurse -> unchoose; `start` index for combinations, `used[]` for permutations.

| # | File | LC | Difficulty | Pattern | Tags |
|---|---|---|---|---|---|
| 01 | `01-subsets.cpp` | 78 | Medium | backtracking, record every node | ByteDance |
| 02 | `02-permutations.cpp` | 46 | Medium | backtracking with used[] array | — |
| 03 | `03-combination-sum.cpp` | 39 | Medium | sorted backtracking, reuse via recurse on i | Apple, ByteDance, Snowflake |
| 04 | `04-word-search.cpp` | 79 | Medium | grid DFS, mark cell in place | — |
| 05 | `optional/12-backtracking/05-restore-ip.cpp` | 93 | Medium | backtracking over 4 parts of 1-3 digits | ByteDance |
| 06 | `optional/12-backtracking/06-palindrome-partitioning.cpp` | 131 | Medium | backtracking on palindromic prefixes | — |
| 07 | `optional/12-backtracking/07-n-queens.cpp` | 51 | Hard | row backtracking with column/diagonal flags | ByteDance |
| 08 | `optional/12-backtracking/08-pair-up-no-rematch.cpp` | — | Medium | backtracking perfect matching | Amazon |
| 09 | `optional/12-backtracking/09-partition-k-equal-subsets.cpp` | 698 | Medium | assign items to buckets with pruning | — |

Apple variants: subsets with sum = target -> 03 combination-sum (each element once, skip duplicates).

## 13-dp

Define the state in one sentence, then the transition and base case; roll arrays when only the last rows matter.

| # | File | LC | Difficulty | Pattern | Tags |
|---|---|---|---|---|---|
| 01 | `01-house-robber.cpp` | 198 | Medium | 1D DP, take or skip | Apple, ByteDance |
| 02 | `02-coin-change.cpp` | 322 | Medium | unbounded knapsack DP | Snowflake |
| 03 | `03-longest-increasing-subsequence.cpp` | 300 | Medium | O(n^2) DP; patience tails binary search | ByteDance |
| 04 | `04-longest-common-subsequence.cpp` | 1143 | Medium | 2D DP over two prefixes | ByteDance |
| 05 | `optional/13-dp/05-edit-distance.cpp` | 72 | Medium | 2D DP, replace/delete/insert | Apple |
| 06 | `06-word-break.cpp` | 139 | Medium | prefix DP over split points | Amazon |
| 07 | `07-partition-equal-subset-sum.cpp` | 416 | Medium | 0/1 knapsack subset sum | Apple |
| 08 | `optional/13-dp/08-ones-and-zeroes.cpp` | 474 | Medium | 0/1 knapsack, two capacities | Amazon |
| 09 | `optional/13-dp/09-longest-palindromic-substring.cpp` | 5 | Medium | expand around center | Apple, ByteDance |
| 10 | `optional/13-dp/10-max-product-subarray.cpp` | 152 | Medium | Kadane tracking max and min | — |
| 11 | `11-best-time-stock.cpp` | 121 | Easy | running min price, one pass | Apple |
| 12 | `optional/13-dp/12-stock-cooldown.cpp` | 309 | Medium | three-state machine DP | — |
| 13 | `optional/13-dp/13-regex-matching.cpp` | 10 | Hard | 2D DP, star zero or more | ByteDance |
| 14 | `optional/13-dp/14-burst-balloons.cpp` | 312 | Hard | interval DP on last burst | ByteDance |
| 15 | `15-unique-paths.cpp` | 62 | Medium | grid DP, rolling row | Google |
| 16 | `16-maximum-subarray.cpp` | 53 | Medium | Kadane | Google |
| 17 | `optional/13-dp/17-longest-increasing-path-matrix.cpp` | 329 | Hard | DFS + memo on a grid | Google |

Apple variants: subset sum to target, last stone weight II (LC 1049) -> 07 partition-equal-subset-sum (0/1 knapsack); knight probability (LC 688) -> grid DP over steps.

## 14-design

Data-structure design classes (LRU, circular buffer, hit counter, freq stack, ...): pick the combination of structures first (list + map, vector + map, ...), state each operation's cost, then code. Anything that fits another topic lives there instead (median stream -> heap, trie -> trie).

| # | File | LC | Difficulty | Pattern | Tags |
|---|---|---|---|---|---|
| 01 | `01-lru-cache.cpp` | 146 | Medium | doubly linked list + hash map | Amazon, Apple, ByteDance, Snowflake |
| 02 | `02-circular-queue.cpp` | 622 | Medium | ring buffer, head + count | Apple |
| 03 | `03-hit-counter.cpp` | 362 | Medium | sliding window queue; circular buckets | Apple, Snowflake |
| 04 | `optional/14-design/04-freq-stack.cpp` | 895 | Hard | frequency -> stack of values, maxFreq | Amazon |
| 05 | `05-insert-delete-getrandom.cpp` | 380 | Medium | vector + index map, swap-pop | Apple |
| 06 | `06-time-map.cpp` | 981 | Medium | per-key history + binary search | Apple, ByteDance, Snowflake |
| 07 | `optional/14-design/07-first-unique.cpp` | 1429 | Medium | queue + count, lazy cleanup | Amazon |
| 08 | `optional/14-design/08-lfu-cache.cpp` | 460 | Hard | list per frequency + minFreq | Apple, ByteDance |
| 09 | `09-design-hashmap.cpp` | 706 | Easy | separate chaining buckets | ByteDance, Snowflake |
| 10 | `10-flatten-nested-iterator.cpp` | 341 | Medium | lazy DFS, stack of (list, index) | Apple |
| 11 | `optional/14-design/11-exam-room.cpp` | 855 | Medium | ordered set, scan gaps for max distance | Apple |
| 12 | `12-shuffle-an-array.cpp` | 384 | Medium | Fisher–Yates | Google |
| 13 | `optional/14-design/13-range-sum-query-mutable.cpp` | 307 | Medium | Fenwick tree | — |

Apple variants: snapshot array (LC 1146) -> 06 time-map (per-key history + binary search); memory allocator (LC 2502), task manager (LC 3408) -> ordered set + map as in 11 exam-room.

## 15-trie

26 child pointers + an end flag; DFS on the trie for wildcards and grid search.

| # | File | LC | Difficulty | Pattern | Tags |
|---|---|---|---|---|---|
| 01 | `01-implement-trie.cpp` | 208 | Medium | trie with 26 child pointers | Apple |
| 02 | `optional/15-trie/02-add-search-word.cpp` | 211 | Medium | trie + DFS for wildcard | ByteDance |
| 03 | `optional/15-trie/03-word-search-ii.cpp` | 212 | Hard | trie + grid backtracking | Amazon, Snowflake |

## 16-bit-math-matrix

XOR pairs cancel; boundaries for matrix walks; transpose + reverse for rotation.

| # | File | LC | Difficulty | Pattern | Tags |
|---|---|---|---|---|---|
| 01 | `01-spiral-matrix.cpp` | 54 | Medium | four shrinking bounds | Apple, ByteDance |
| 02 | `02-rotate-image.cpp` | 48 | Medium | transpose then reverse rows | — |
| 03 | `03-single-number.cpp` | 136 | Easy | XOR cancels pairs | — |
| 04 | `04-bit-ops.cpp` | — | Easy | bit masks, x & (x - 1) popcount | Apple |
| 05 | `optional/16-bit-math-matrix/05-counting-bits.cpp` | 338 | Easy | DP on i >> 1 | — |
| 06 | `optional/16-bit-math-matrix/06-total-hamming-distance.cpp` | 477 | Medium | count ones per bit, ones * zeros | Apple |
| 07 | `optional/16-bit-math-matrix/07-string-to-integer-atoi.cpp` | 8 | Medium | char scan with pre-multiply overflow check | Apple |
| 08 | `08-count-primes.cpp` | 204 | Medium | trial division to √n + sieve | Google |
| 09 | `optional/16-bit-math-matrix/09-numbers-same-consecutive-differences.cpp` | 967 | Medium | build numbers digit by digit (BFS) | Google |
| 10 | `10-pow-x-n.cpp` | 50 | Medium | exponentiation by squaring | Google |
| 11 | `11-multiply-strings.cpp` | 43 | Medium | big-number arithmetic on digit strings | Google |
| 12 | `optional/16-bit-math-matrix/12-max-points-on-a-line.cpp` | 149 | Hard | geometry with hashing (reduced slope) | Google |
