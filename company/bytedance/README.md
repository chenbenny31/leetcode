# ByteDance / TikTok

## Inference Infra sprint · Dec 16–20

Files are numbered by evidence (see the reference index): your own round first, then
problems reported in ByteDance / TikTok rounds, the most often reported first, then
infra practice, then topic practice. Before the drills below, do 03–05 and 09–10:
they are the most reported AI Infra questions. Read just the
prompt first. Spend 5 minutes clarifying, 35 coding, 10 testing and 10 on a
changed requirement. For a hard problem allow another 15 minutes.

| Day | Timed drills | Check before moving on |
|---|---|---|
| Dec 16 | 08 · LC 1059 → 06 · weighted independent set | Reachable cycles vs shared subgraphs. Ask whether the input is a forest before applying tree DP. |
| Dec 17 | 47 · LC 1882 → 45 · LC 410 adaptation | Release every tied server. Prove why at most k groups suffices for nonnegative weights. |
| Dec 18 | 07 · LC 312 | Explain the last balloon and empty intervals. |
| Dec 19 | 46 · sliding median → 43 · prefix router | 46 emits warm-up results and uses the lower median. Standard LC 480 averages two middle values and waits for a full window. For 43, expire all completions at time t before routing. |
| Dec 20 | 48 · LC 2402 → retry a miss | Preserve duration and use the room ID to break ties. Try Go for the pairing rehearsal. |

**Rotate topics.** After 47, use 33 or 35 instead of another heap drill if
time is short. For a second pass choose one of 14/54, 32/39, 49/51 and 52/53.
For a concurrency follow-up use 31 and race two checkouts for one item.

**Most reported in AI Infra rounds** (xhs roundup, 2026-12-17): LRU (03, then 04), URL
parse (05), LC 215 (09) and LC 50 (10). Do these before any hard drill. Many of
those rounds use ACM mode: read stdin and print the exact output yourself.

**Evidence.** 06, 08 and 07 are mapped from your saved TT Infra notes.
The [public summary](https://www.1point3acres.com/interview/thread/1194630)
mentions graph questions but hides the full prompts. The tree constraint in
06 is a practice assumption. 43, 45, 46, 47 and 48 are drills. No exact
question is confirmed for the upcoming team.

## Runnable follow-ups

Start with 46, 30 and 44. For each, run the base on a small example, state
the invariant and then write the optimized version from scratch. These are
practice extensions. The original source labels refer to the base prompts.

| ID | Extension | Entry point |
|---|---|---|
| [01](ref/01-fifo-cpu-scheduler.py) | Segment tree for first fit | `schedule_segment_tree` |
| [01](ref/01-fifo-cpu-scheduler.py) | Pool CPUs across nodes and wait for the next completion | `schedule_pooled` |
| [02](ref/02-peak-temperature-stream.py) | Two deques and out-of-order arrival buffering | `temperature_ranges`, `peaks_with_lateness` |
| [06](ref/06-tree-max-independent-set.py) | General graph up to 40 vertices | `max_graph_mitm` |
| [06](ref/06-tree-max-independent-set.py) | Ring DP and stack-safe forest DP | `max_ring`, `max_forest_iterative` |
| [07](ref/07-burst-balloons.py) | Stick cutting and optimal burst order | `min_cost_cuts`, `burst_order` |
| [08](ref/08-all-paths-lead-to-destination.py) | Deep paths and a cycle or wrong-terminal witness | `leads_to_destination_iterative`, `bad_path` |
| [11](ref/11-attention-numpy.py) | Tiled causal attention with online softmax | `attention_tiled` |
| [15](ref/15-search-rotated-array.py) | Duplicates and rotated minimum | `search_with_dups`, `find_min` |
| [20](ref/20-inorder-successor.py) | BST successor without parent pointers (LC 285) | `bst_successor` |
| [30](ref/30-video-watch-time.py) | Fenwick prefix maximum with subsequence reconstruction | `watch_time_fenwick` |
| [31](ref/31-checkout.py) | Atomic checkout with per-item locks | `checkout_items` |
| [32](ref/32-fuel-grid.py) | Forward-only 3D DP and unit-cost BFS | `min_cost_forward`, `min_cost_unit` |
| [33](ref/33-decode-string.py) | Deep nesting and a decoded length limit | `decode_iterative`, `decode_bounded` |
| [35](ref/35-course-schedule.py) | Topological order and critical path | `course_plan` |
| [37](ref/37-interview-slots.py) | Minimum total start time among maximum matchings | `schedule_early` |
| [41](ref/41-prefix-cache-lru.py) | Collision-safe prefix keys and active request pins | `prefix_hits_pinned` |
| [42](ref/42-continuous-batching-sim.py) | Event-driven continuous batching for very long outputs | `simulate_events` |
| [43](ref/43-least-loaded-router.py) | Weighted routing with a bounded lazy load heap | `route_weighted` |
| [44](ref/44-nvlink-domains.py) | Union-find and a segment tree for dynamic best fit | `run_indexed` |
| [45](ref/45-pipeline-stage-split.py) | Recover exactly k nonempty pipeline stages | `split_stages` |
| [46](ref/46-latency-sliding-median.py) | Two heaps, lazy deletion, bounded storage and exact p99 | `window_medians_heaps` |
| [47](ref/47-process-tasks-using-servers.py) | Variable-speed server scheduling | `assign_by_speed` |
| [48](ref/48-meeting-rooms-iii.py) | Capacity-constrained room scheduling | `most_booked_by_size` |
| [49](ref/49-car-pooling.py) | Sparse difference sweep for large stop IDs | `car_pooling_sparse` |
| [53](ref/53-total-hamming-distance.py) | Online Hamming distance totals | `hamming_totals` |

For 46 use positive k. The default returns one lower median per arrival.
Pass `standard=True` for LC 480 or `percent=99` for nearest-rank p99. Count live entries separately from
physical heap entries. Test [1, 3, 5] with k=2, duplicate values and a long
increasing stream. The rebuild keeps storage bounded on monotone input.

## Reference index

Read the header, state the assumption that changes the algorithm, then code the base.
Reserve ten minutes to change one constraint and walk through a failing case.
Run from the repo root with `python3 -B company/bytedance/ref/01-fifo-cpu-scheduler.py`.

**First-hand** (your own ByteDance round)

| # | Drill | Source | Data structure under the story | Follow-up to rehearse |
|---|---|---|---|---|
| 01 | [FIFO CPU scheduler](ref/01-fifo-cpu-scheduler.py) | Your round | completion heap + node scan | Replace the node scan with a max segment tree. |
| 02 | [Peak temperature stream](ref/02-peak-temperature-stream.py) | Your round (monotonic queue clue) | monotonic deque, expire by time | Track both extremes and handle equal timestamps. |

**Reported in ByteDance / TikTok rounds.** 03–05 and 09–10 are the most reported AI Infra questions; 06–08 and 11–15 are full rounds from 1point3acres; 16–29 were reported once in (AI) infra rounds; 30–39 come from other teams or older posts.

| # | Drill | Source | Data structure under the story | Follow-up to rehearse |
|---|---|---|---|---|
| 03 | [LRU Cache](ref/03-lru-cache.py) · LC 146 | AI Infra ×3 (xhs [4](https://www.rednote.com/discovery/item/6b0a6326000000002b026ed4), [16](https://www.rednote.com/discovery/item/6a6c27310000000025017b9a), [20](https://www.rednote.com/discovery/item/6ab126d9000000003501c2ba)) | dict + doubly linked list with sentinels | Add expiry (04); thread-safe; LFU. |
| 04 | [LRU with expiry](ref/04-lru-ttl-cache.py) · LC 146 + TTL | [AI Infra written test, xhs](https://www.rednote.com/discovery/item/6b0a6326000000002b026ed4) | OrderedDict, expiry checked on read | Expired keys still hold slots: add an expiry heap. |
| 05 | [URL parse](ref/05-url-parse.py) | AI Infra R1 ×3 (xhs [8](https://www.rednote.com/discovery/item/6ab2030c0000000031003353), [9](https://www.rednote.com/discovery/item/6acc7ac200000000140322a4), [10](https://www.rednote.com/discovery/item/6adb7594000000002c0133b4)) | peel parts off from the outside in | ACM mode: read stdin, print the exact format. |
| 06 | [Max-weight independent set](ref/06-tree-max-independent-set.py) | [TT Infra R1, 2026-10](https://www.1point3acres.com/interview/thread/1194630) | tree DP (take, skip), LC 337 | Ask first: a general graph is NP-hard; ring = House Robber II. |
| 07 | [Burst balloons](ref/07-burst-balloons.py) | TT Infra R2, 2026-10 (LC 312) | interval DP on the last balloon | Reconstruct an optimal burst order. |
| 08 | [All paths lead to destination](ref/08-all-paths-lead-to-destination.py) | TT Infra R3, same post (LC 1059) | recursive three-color DFS | Handle deep paths iteratively, then return a failing path. |
| 09 | [Kth largest](ref/09-kth-largest.py) · LC 215 | AI Infra R1 ([xhs 9](https://www.rednote.com/discovery/item/6acc7ac200000000140322a4)), GPU scheduling R1 ([18](https://www.rednote.com/discovery/item/6aaf4f930000000029018309)) | size-k min-heap | Quickselect; streaming (LC 703). |
| 10 | [Pow(x, n)](ref/10-pow-x-n.py) · LC 50 | AI Infra ×3 (xhs [4](https://www.rednote.com/discovery/item/6b0a6326000000002b026ed4), [8](https://www.rednote.com/discovery/item/6ab2030c0000000031003353), [10](https://www.rednote.com/discovery/item/6adb7594000000002c0133b4)) | exponentiation by squaring | Float exponent: say exp(y · ln x); modular pow. |
| 11 | [Attention in numpy](ref/11-attention-numpy.py) | MLE / RS / RE R2 ("MHA + vLLM"), PracHub ×2 | causal multi-head attention + KV-cache decode | GQA: repeat K / V heads per group. |
| 12 | [Reverse the order of k-groups](ref/12-reverse-group-order.py) | [MLE / RS / RE R1, 2025 Q4](https://www.1point3acres.com/interview/thread/1180698) (LC 25 variant) | cut a group, push it on the front | LC 25 itself (13). |
| 13 | [Reverse nodes in k-group](ref/13-reverse-k-group.py) · LC 25 | AI Infra R1 ([xhs 9](https://www.rednote.com/discovery/item/6acc7ac200000000140322a4)) | count, then reverse group by group | Reverse the short tail too; recursive. |
| 14 | [Count interesting subarrays](ref/14-count-interesting-subarrays.py) | MLE / RS / RE R3, same post (LC 2845 variant) | prefix count mod m + frequency map | Sum instead of count (LC 974 family). |
| 15 | [Search rotated array](ref/15-search-rotated-array.py) | [27NG SRE R1, 2026-12](https://www.1point3acres.com/interview/thread/1200437) (LC 33) | one half is always sorted | Handle duplicates (LC 81) or find the minimum (LC 153). |
| 16 | [Two-level cache](ref/16-two-level-cache.py) | AI Infra, xhs [4] | L1 LRU + shared L2, MISSING marker, one lock per key | TTL with jitter; Bloom filter for fake ids. |
| 17 | [Rate limiter with expiry](ref/17-rate-limiter.py) | AI Infra, same xhs post | per-key deque, keys ordered by last hit | Token bucket; Redis INCR + EXPIRE across machines. |
| 18 | [Linked list cycle](ref/18-list-cycle-ii.py) · LC 141 / 142 | AI Infra R1 ([xhs 9](https://www.rednote.com/discovery/item/6acc7ac200000000140322a4)) | Floyd slow / fast | Why the second walk meets at the entry. |
| 19 | [Reverse linked list](ref/19-reverse-list.py) · LC 206 | AI Infra R2 (xhs [3](https://www.rednote.com/discovery/item/6b1a6aa80000000028010777), [4](https://www.rednote.com/discovery/item/6b0a6326000000002b026ed4)) | pointer reversal | Thread-safe version out loud: one lock, or build aside and swap the head. |
| 20 | [Next inorder node](ref/20-inorder-successor.py) · Jianzhi 8 / LC 285 | [AI Infra R1, xhs](https://www.rednote.com/discovery/item/6accb631000000000a02323c) | right subtree's leftmost, else climb | BST without parent pointers. |
| 21 | [Walk on a ring](ref/21-ring-walk.py) | AI Infra, xhs [4] | DP over positions | n up to 1e18: matrix fast power. |
| 22 | [Median of two sorted arrays](ref/22-median-two-sorted-arrays.py) · LC 4 | AI Infra campus ([xhs 4](https://www.rednote.com/discovery/item/6b0a6326000000002b026ed4)) | kth smallest, drop k // 2 per step | Cut in the shorter array, O(log min). |
| 23 | [Inner islands larger than K](ref/23-islands-over-k.py) | [TikTok 27NG VO, xhs](https://www.rednote.com/discovery/item/6a7dca000000000025007d07) (possibly an ad account) | iterative DFS, area + border flag | Grid too big for memory: row strips + union-find. |
| 24 | [Zigzag level order](ref/24-zigzag-level-order.py) · LC 103 | [Big-model infra R1, xhs](https://www.rednote.com/discovery/item/6aa0c6ec000000002a02c60c) | BFS by level, reverse every other level | Two stacks instead of reverse. |
| 25 | [Meeting rooms II](ref/25-meeting-rooms-ii.py) · LC 253 | Search / rec infra ([xhs 21](https://www.rednote.com/discovery/item/6accddd0000000001a0312b0)): rooms for live streams | sort by start + end-time heap | Return each stream's room id (48). |
| 26 | [Longest substring without repeats](ref/26-longest-substring-no-repeat.py) · LC 3 | Compute SRE 2026-12 ([xhs 35](https://www.rednote.com/discovery/item/6b16661c000000000a03ffef)) | window + last index | Return the substring itself. |
| 27 | [Time-based KV store](ref/27-time-map.py) · LC 981 | TikTok US Data Arch, AI/ML Infra ([xhs 23](https://www.rednote.com/discovery/item/69deccd6000000002103bb39)) | per-key history + binary search | Output must match the sample exactly; thread safety. |
| 28 | [Best time to buy and sell](ref/28-best-time-stock.py) · LC 121 / 122 | AI Infra ([xhs 4](https://www.rednote.com/discovery/item/6b0a6326000000002b026ed4)) | running min | Unlimited transactions (122). |
| 29 | [Two Sum](ref/29-two-sum.py) · LC 1 | [Cloud Infra SRE, 2025](https://www.1point3acres.com/home/thread/1142554); AI Infra variant ([xhs 4](https://www.rednote.com/discovery/item/6b0a6326000000002b026ed4)) | dict of earlier values | Duplicates, each element used once. |
| 30 | [Video watch time](ref/30-video-watch-time.py) | [New grad, Dec 2025](https://leetcode.com/discuss/post/7392324/) | subsequence DP | Clarify the cap and whether a video may follow itself. |
| 31 | [Inventory checkout](ref/31-checkout.py) | [Backend new grad](https://leetcode.com/discuss/post/4595285/) | validate, then commit | Two buyers racing for one unit; one mutex over both passes. |
| 32 | [Fuel grid](ref/32-fuel-grid.py) | [SDE screen, Apr 2026](https://www.1point3acres.com/bbs/thread-1172146-1-1.html) | Dijkstra over (cell, fuel) | Huge tanks: the cap and dominance rule. |
| 33 | [Decode String](ref/33-decode-string.py) · LC 394 | [SDE II onsite](https://leetcode.com/discuss/post/2409908/) | Recursive parsing | `10[a2[b]]` · Reject output beyond a byte budget before allocating it. |
| 34 | [Verify Preorder Serialization](ref/34-verify-preorder.py) · LC 331 | [SDE II onsite](https://leetcode.com/discuss/post/2409908/) | Tree invariant | `9,#,#,2,#` · Explain why checking only the final balance fails. |
| 35 | [Course Schedule](ref/35-course-schedule.py) · LC 207 | Topic practice | Topological sort | `A cycle disconnected from course 0` · Return a valid order, then the earliest parallel finish time. |
| 36 | [Minimum size subarray sum](ref/36-min-size-subarray-sum.py) · LC 209 | [TikTok Backend Infra, 2023](https://www.1point3acres.com/interview/thread/965496) | window that shrinks while valid | Negative values (LC 862). |
| 37 | [Interview slots](ref/37-interview-slots.py) | [Phone screen, May 2022](https://leetcode.com/discuss/post/2064796/tiktok-phone-interview-schedule/) | bipartite matching | When two different start times still conflict. |
| 38 | [Word Ladder](ref/38-word-ladder.py) · LC 127 | LC 126 in a TikTok MLE Infra VO ([xhs 14](https://www.rednote.com/discovery/item/68b326be000000001d01b47c), possibly an ad account) | BFS on an implicit graph | All shortest ladders (LC 126): parents per layer, then backtrack. |
| 39 | [Word Search](ref/39-word-search.py) · LC 79 | [Android, similar only](https://leetcode.com/discuss/post/6802671/) | Backtracking | `AB on a two-cell row, search ABA` · Restore the board even after a successful search. |

**Infra practice** (not reported: hard-core data structures wrapped in inference-infra logic, the way round 01 wrapped first fit in a CPU scheduler)

| # | Drill | Source | Data structure under the story | Follow-up to rehearse |
|---|---|---|---|---|
| 40 | [KV block allocator](ref/40-kv-block-allocator.py) | Infra practice | free list + refcount + copy-on-write | Preempt the newest sequence when blocks run out. |
| 41 | [Prefix cache](ref/41-prefix-cache-lru.py) | Infra practice | exact prefix keys + doubly linked LRU (LC 146) | Don't evict blocks that running requests use. |
| 42 | [Continuous batching](ref/42-continuous-batching-sim.py) | Infra practice | step simulation, FIFO queue, capacity counter | Drop head-of-line blocking without starving big requests. |
| 43 | [Least-loaded router](ref/43-least-loaded-router.py) | Infra practice | two heaps, lazy deletion | Load in tokens, not requests. |
| 44 | [NVLink domains](ref/44-nvlink-domains.py) | Infra practice | union-find with a sum per root, best fit | Index free capacity with a segment tree and break ties by minimum GPU id. |
| 45 | [Pipeline stage split](ref/45-pipeline-stage-split.py) | Infra practice | binary search on the answer (LC 410, 1011) | Return the cut points. |
| 46 | [Latency sliding median](ref/46-latency-sliding-median.py) | Infra practice | sorted window with lower bound (LC 480) | Two heaps with lazy deletion. |

**Recommended / topic practice** (not reported)

| # | Drill | Source | Data structure under the story | Follow-up to rehearse |
|---|---|---|---|---|
| 47 | [Process tasks using servers](ref/47-process-tasks-using-servers.py) | LC 1882, recommended (not reported) | free heap + busy heap | Servers of different speeds. |
| 48 | [Meeting rooms III](ref/48-meeting-rooms-iii.py) | LC 2402, recommended (not reported) | free-room heap + (end, room) heap | Rooms of different sizes. |
| 49 | [Car Pooling](ref/49-car-pooling.py) · LC 1094 | Topic practice | Sweep line | `Pickup at the same stop as a drop-off` · Handle coordinates up to 10^12 without a dense array. |
| 50 | [3Sum](ref/50-three-sum.py) · LC 15 | Topic practice | Two pointers | `Four zeros` · Return index triples instead of unique value triples. |
| 51 | [Remove K Digits](ref/51-remove-k-digits.py) · LC 402 | Topic practice | Greedy stack | `112, remove one` · Explain why equal digits must stay and when to trim the tail. |
| 52 | [Add and Search Words](ref/52-add-search-word.py) · LC 211 | Topic practice | Trie | `Add car, query ca and c.r` · Bound the search when many characters are wildcards. |
| 53 | [Total Hamming Distance](ref/53-total-hamming-distance.py) · LC 477 | Topic practice | Bit counting | `Two copies of 0 and one 1` · Update the pair sum as values arrive. |
| 54 | [Minimum Window Substring](ref/54-min-window-substring.py) · LC 76 | Topic practice | Sliding window | `AAB in ABBA` · Keep multiplicities and return the leftmost shortest answer. |

Every reported problem now has a file here. 03, 09, 10, 13, 18, 19, 22, 25–29, 36
and 38 are copies from `select/py/`; their headers say where from and what the evidence
is. The roundup and where each item is covered: `~/Code/interview/jd/bytedance_mianjing.md`.
Concepts: `~/Code/interview/bagu/WALK_LLM.md`, `WALK_AIINFRA.md`, `WALK_K8S.md`; the whole
plan is `~/Code/interview/jd/bytedance.md`.

For 01, confirm the placement rule. With nodes `[4, 3]` and tasks
`[[3, 0, 4], [4, 0, 2]]`, first fit gives `[0, 4]` and best fit gives `[0, 0]`.
The [shared scheduler](../../select/py/extend/10-heap/09-first-fit-scheduler.py)
uses a different field order. Here tasks are `[cpu_need, start, duration]`.

For 02, the time window is a practice reconstruction. If the prompt counts readings,
use [LC 239](../../select/py/extend/03-sliding-window/04-sliding-window-max.py).
If it asks for the next warmer day, use [LC 739](../../select/py/must/05-stack/03-daily-temperatures.py).

**3D DP drill for 32.** The report describes three state dimensions. With four-way
movement and nonnegative costs, solve the cyclic graph with Dijkstra. Restrict moves
to right and down for the practice follow-up. Now fill `dp[row][col][fuel]` in row
order. Compare with [LC 1293](../../select/py/extend/09-advanced-graphs/03-grid-obstacles-elimination.py),
where each step has equal cost and the budget pays only for obstacles.

**Slot assumption for 37.** The report gives intervals and a duration. The solution
assumes aligned slots. For arbitrary starts, overlapping bookings on the same host
can conflict even when their start times differ.
