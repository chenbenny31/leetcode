# ByteDance / TikTok

## Inference Infra sprint · Dec 16–20

Use the IDs below for practice order. File numbers stay fixed. Read just the
prompt first. Spend 5 minutes clarifying, 35 coding, 10 testing and 10 on a
changed requirement. For a hard problem allow another 15 minutes.

| Day | Timed drills | Check before moving on |
|---|---|---|
| Dec 16 | 04 · LC 1059 → 03 · weighted independent set | Reachable cycles vs shared subgraphs. Ask whether the input is a forest before applying tree DP. |
| Dec 17 | 17 · LC 1882 → 12 · LC 410 adaptation | Release every tied server. Prove why at most k groups suffices for nonnegative weights. |
| Dec 18 | 07 · LC 312 | Explain the last balloon and empty intervals. |
| Dec 19 | 16 · sliding median → 11 · prefix router | 16 emits warm-up results and uses the lower median. Standard LC 480 averages two middle values and waits for a full window. For 11, expire all completions at time t before routing. |
| Dec 20 | 18 · LC 2402 → retry a miss | Preserve duration and use the room ID to break ties. Try Go for the pairing rehearsal. |

**Rotate topics.** After 17, use 23 or 26 instead of another heap drill if
time is short. For a second pass choose one of 06/32, 21/25, 28/29 and 30/31.
For a concurrency follow-up use 20 and race two checkouts for one item.

**Evidence.** 03, 04 and 07 are mapped from your saved TT Infra notes.
The [public summary](https://www.1point3acres.com/interview/thread/1194630)
mentions graph questions but hides the full prompts. The tree constraint in
03 is a practice assumption. 11, 12, 16, 17 and 18 are drills. No exact
question is confirmed for the upcoming team.

## Runnable follow-ups

Start with 16, 19 and 14. For each, run the base on a small example, state
the invariant and then write the optimized version from scratch. These are
practice extensions. The original source labels refer to the base prompts.

| ID | Extension | Entry point |
|---|---|---|
| [01](ref/01-fifo-cpu-scheduler.py) | Segment tree for first fit | `schedule_segment_tree` |
| [01](ref/01-fifo-cpu-scheduler.py) | Pool CPUs across nodes and wait for the next completion | `schedule_pooled` |
| [02](ref/02-peak-temperature-stream.py) | Two deques and out-of-order arrival buffering | `temperature_ranges`, `peaks_with_lateness` |
| [03](ref/03-tree-max-independent-set.py) | General graph up to 40 vertices | `max_graph_mitm` |
| [03](ref/03-tree-max-independent-set.py) | Ring DP and stack-safe forest DP | `max_ring`, `max_forest_iterative` |
| [04](ref/04-all-paths-lead-to-destination.py) | Deep paths and a cycle or wrong-terminal witness | `leads_to_destination_iterative`, `bad_path` |
| [07](ref/07-burst-balloons.py) | Stick cutting and optimal burst order | `min_cost_cuts`, `burst_order` |
| [08](ref/08-search-rotated-array.py) | Duplicates and rotated minimum | `search_with_dups`, `find_min` |
| [09](ref/09-attention-numpy.py) | Tiled causal attention with online softmax | `attention_tiled` |
| [11](ref/11-least-loaded-router.py) | Weighted routing with a bounded lazy load heap | `route_weighted` |
| [12](ref/12-pipeline-stage-split.py) | Recover exactly k nonempty pipeline stages | `split_stages` |
| [13](ref/13-prefix-cache-lru.py) | Collision-safe prefix keys and active request pins | `prefix_hits_pinned` |
| [14](ref/14-nvlink-domains.py) | Union-find and a segment tree for dynamic best fit | `run_indexed` |
| [15](ref/15-continuous-batching-sim.py) | Event-driven continuous batching for very long outputs | `simulate_events` |
| [16](ref/16-latency-sliding-median.py) | Two heaps, lazy deletion, bounded storage and exact p99 | `window_medians_heaps` |
| [17](ref/17-process-tasks-using-servers.py) | Variable-speed server scheduling | `assign_by_speed` |
| [18](ref/18-meeting-rooms-iii.py) | Capacity-constrained room scheduling | `most_booked_by_size` |
| [19](ref/19-video-watch-time.py) | Fenwick prefix maximum with subsequence reconstruction | `watch_time_fenwick` |
| [20](ref/20-checkout.py) | Atomic checkout with per-item locks | `checkout_items` |
| [21](ref/21-fuel-grid.py) | Forward-only 3D DP and unit-cost BFS | `min_cost_forward`, `min_cost_unit` |
| [22](ref/22-interview-slots.py) | Minimum total start time among maximum matchings | `schedule_early` |
| [23](ref/23-decode-string.py) | Deep nesting and a decoded length limit | `decode_iterative`, `decode_bounded` |
| [26](ref/26-course-schedule.py) | Topological order and critical path | `course_plan` |
| [28](ref/28-car-pooling.py) | Sparse difference sweep for large stop IDs | `car_pooling_sparse` |
| [31](ref/31-total-hamming-distance.py) | Online Hamming distance totals | `hamming_totals` |

For 16 use positive k. The default returns one lower median per arrival.
Pass `standard=True` for LC 480 or `percent=99` for nearest-rank p99. Count live entries separately from
physical heap entries. Test [1, 3, 5] with k=2, duplicate values and a long
increasing stream. The rebuild keeps storage bounded on monotone input.

## Reference index

Read the header, state the assumption that changes the algorithm, then code the base.
Reserve ten minutes to change one constraint and walk through a failing case.
Run from the repo root with `python3 -B company/bytedance/ref/01-fifo-cpu-scheduler.py`.

| # | Drill | Source | Data structure under the story | Follow-up to rehearse |
|---|---|---|---|---|
| 01 | [FIFO CPU scheduler](ref/01-fifo-cpu-scheduler.py) | Your round | completion heap + node scan | Replace the node scan with a max segment tree. |
| 02 | [Peak temperature stream](ref/02-peak-temperature-stream.py) | Your round (monotonic queue clue) | monotonic deque, expire by time | Track both extremes and handle equal timestamps. |
| 03 | [Max-weight independent set](ref/03-tree-max-independent-set.py) | [TT Infra R1, 2026-10](https://www.1point3acres.com/interview/thread/1194630) | tree DP (take, skip), LC 337 | Ask first: a general graph is NP-hard; ring = House Robber II. |
| 04 | [All paths lead to destination](ref/04-all-paths-lead-to-destination.py) | TT Infra R3, same post (LC 1059) | recursive three-color DFS | Handle deep paths iteratively, then return a failing path. |
| 05 | [Reverse the order of k-groups](ref/05-reverse-group-order.py) | [MLE / RS / RE R1, 2025 Q4](https://www.1point3acres.com/interview/thread/1180698) (LC 25 variant) | cut a group, push it on the front | LC 25 itself (`select/py/extend/06-linked-list/05`). |
| 06 | [Count interesting subarrays](ref/06-count-interesting-subarrays.py) | MLE / RS / RE R3, same post (LC 2845 variant) | prefix count mod m + frequency map | Sum instead of count (LC 974 family). |
| 07 | [Burst balloons](ref/07-burst-balloons.py) | TT Infra R2, 2026-10 (LC 312) | interval DP on the last balloon | Reconstruct an optimal burst order. |
| 08 | [Search rotated array](ref/08-search-rotated-array.py) | [27NG SRE R1, 2026-12](https://www.1point3acres.com/interview/thread/1200437) (LC 33) | one half is always sorted | Handle duplicates (LC 81) or find the minimum (LC 153). |
| 09 | [Attention in numpy](ref/09-attention-numpy.py) | MLE / RS / RE R2 ("MHA + vLLM"), PracHub ×2 | causal multi-head attention + KV-cache decode | GQA: repeat K / V heads per group. |
| 10 | [KV block allocator](ref/10-kv-block-allocator.py) | Infra practice | free list + refcount + copy-on-write | Preempt the newest sequence when blocks run out. |
| 11 | [Least-loaded router](ref/11-least-loaded-router.py) | Infra practice | two heaps, lazy deletion | Load in tokens, not requests. |
| 12 | [Pipeline stage split](ref/12-pipeline-stage-split.py) | Infra practice | binary search on the answer (LC 410, 1011) | Return the cut points. |
| 13 | [Prefix cache](ref/13-prefix-cache-lru.py) | Infra practice | exact prefix keys + doubly linked LRU (LC 146) | Don't evict blocks that running requests use. |
| 14 | [NVLink domains](ref/14-nvlink-domains.py) | Infra practice | union-find with a sum per root, best fit | Index free capacity with a segment tree and break ties by minimum GPU id. |
| 15 | [Continuous batching](ref/15-continuous-batching-sim.py) | Infra practice | step simulation, FIFO queue, capacity counter | Drop head-of-line blocking without starving big requests. |
| 16 | [Latency sliding median](ref/16-latency-sliding-median.py) | Infra practice | sorted window with lower bound (LC 480) | Two heaps with lazy deletion. |
| 17 | [Process tasks using servers](ref/17-process-tasks-using-servers.py) | LC 1882, recommended (not reported) | free heap + busy heap | Servers of different speeds. |
| 18 | [Meeting rooms III](ref/18-meeting-rooms-iii.py) | LC 2402, recommended (not reported) | free-room heap + (end, room) heap | Rooms of different sizes. |
| 19 | [Video watch time](ref/19-video-watch-time.py) | [New grad, Dec 2025](https://leetcode.com/discuss/post/7392324/) | subsequence DP | Clarify the cap and whether a video may follow itself. |
| 20 | [Inventory checkout](ref/20-checkout.py) | [Backend new grad](https://leetcode.com/discuss/post/4595285/) | validate, then commit | Two buyers racing for one unit; one mutex over both passes. |
| 21 | [Fuel grid](ref/21-fuel-grid.py) | [SDE screen, Apr 2026](https://www.1point3acres.com/bbs/thread-1172146-1-1.html) | Dijkstra over (cell, fuel) | Huge tanks: the cap and dominance rule. |
| 22 | [Interview slots](ref/22-interview-slots.py) | [Phone screen, May 2022](https://leetcode.com/discuss/post/2064796/tiktok-phone-interview-schedule/) | bipartite matching | When two different start times still conflict. |
| 23 | [Decode String](ref/23-decode-string.py) · LC 394 | [SDE II onsite](https://leetcode.com/discuss/post/2409908/) | Recursive parsing | `10[a2[b]]` · Reject output beyond a byte budget before allocating it. |
| 24 | [Verify Preorder Serialization](ref/24-verify-preorder.py) · LC 331 | [SDE II onsite](https://leetcode.com/discuss/post/2409908/) | Tree invariant | `9,#,#,2,#` · Explain why checking only the final balance fails. |
| 25 | [Word Search](ref/25-word-search.py) · LC 79 | [Android, similar only](https://leetcode.com/discuss/post/6802671/) | Backtracking | `AB on a two-cell row, search ABA` · Restore the board even after a successful search. |
| 26 | [Course Schedule](ref/26-course-schedule.py) · LC 207 | Topic practice | Topological sort | `A cycle disconnected from course 0` · Return a valid order, then the earliest parallel finish time. |
| 27 | [3Sum](ref/27-three-sum.py) · LC 15 | Topic practice | Two pointers | `Four zeros` · Return index triples instead of unique value triples. |
| 28 | [Car Pooling](ref/28-car-pooling.py) · LC 1094 | Topic practice | Sweep line | `Pickup at the same stop as a drop-off` · Handle coordinates up to 10^12 without a dense array. |
| 29 | [Remove K Digits](ref/29-remove-k-digits.py) · LC 402 | Topic practice | Greedy stack | `112, remove one` · Explain why equal digits must stay and when to trim the tail. |
| 30 | [Add and Search Words](ref/30-add-search-word.py) · LC 211 | Topic practice | Trie | `Add car, query ca and c.r` · Bound the search when many characters are wildcards. |
| 31 | [Total Hamming Distance](ref/31-total-hamming-distance.py) · LC 477 | Topic practice | Bit counting | `Two copies of 0 and one 1` · Update the pair sum as values arrive. |
| 32 | [Minimum Window Substring](ref/32-min-window-substring.py) · LC 76 | Topic practice | Sliding window | `AAB in ABBA` · Keep multiplicities and return the leftmost shortest answer. |

Also reported and already in `select/`: LC 209 (TikTok Backend Infra,
2023) and LC 1 (Cloud Infra SRE, 2025). "Infra practice" files are not reported
questions: each wraps a hard-core data structure in inference-infra business logic,
the way round 01 wrapped first fit in a CPU scheduler. Concepts:
`~/Code/interview/bagu/WALK_LLM.md`, `WALK_AIINFRA.md`, `WALK_K8S.md`; the whole plan is
`~/Code/interview/jd/bytedance.md`.

For 01, confirm the placement rule. With nodes `[4, 3]` and tasks
`[[3, 0, 4], [4, 0, 2]]`, first fit gives `[0, 4]` and best fit gives `[0, 0]`.
The [shared scheduler](../../select/py/extend/10-heap/09-first-fit-scheduler.py)
uses a different field order. Here tasks are `[cpu_need, start, duration]`.

For 02, the time window is a practice reconstruction. If the prompt counts readings,
use [LC 239](../../select/py/extend/03-sliding-window/04-sliding-window-max.py).
If it asks for the next warmer day, use [LC 739](../../select/py/must/05-stack/03-daily-temperatures.py).

**3D DP drill for 21.** The report describes three state dimensions. With four-way
movement and nonnegative costs, solve the cyclic graph with Dijkstra. Restrict moves
to right and down for the practice follow-up. Now fill `dp[row][col][fuel]` in row
order. Compare with [LC 1293](../../select/py/extend/09-advanced-graphs/03-grid-obstacles-elimination.py),
where each step has equal cost and the budget pays only for obstacles.

**Slot assumption for 22.** The report gives intervals and a duration. The solution
assumes aligned slots. For arbitrary starts, overlapping bookings on the same host
can conflict even when their start times differ.
