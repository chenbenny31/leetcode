# ByteDance / TikTok

Practice in rank order. Start with your two rounds, then the new-grad reports.
The extensions cover less common techniques from screens where the level was unclear.
Rank reflects relevance to your interviews and how much the task adds to
[`select/`](../../select/README.md). The public reports are individual accounts.
They don't establish company-wide frequency.

Read the header, state the assumption that changes the algorithm, then code the base.
Reserve ten minutes to change one constraint and walk through a failing case.
Run from the repo root with `python3 -B company/bytedance/ref/must/01-fifo-cpu-scheduler.py`.

## Must · type cold

| Rank | Drill | Why it earns a slot | Follow-up to rehearse |
|---|---|---|---|
| 01 | [FIFO CPU scheduler](ref/must/01-fifo-cpu-scheduler.py) | Your round. A blocked head stalls smaller tasks even while CPUs sit idle. | Replace the node scan with a max segment tree. |
| 02 | [Peak temperature stream](ref/must/02-peak-temperature-stream.py) | Your monotonic queue clue. Expire by elapsed time across irregular readings. | Track both extremes and handle equal timestamps. |
| 03 | [Video watch time](ref/must/03-video-watch-time.py) | [New grad, Dec 2025](https://leetcode.com/discuss/post/7392324/). The last selected duration determines which videos can follow. | The interviewer allowed replay. Clarify the cap and whether a video may follow itself. |
| 04 | [Inventory checkout](ref/must/04-checkout.py) | [Backend new grad](https://leetcode.com/discuss/post/4595285/). A rejected cart must leave every item unchanged. | Trace two buyers racing for one unit, then protect both passes with the same mutex. |

For 01, confirm the placement rule. With nodes `[4, 3]` and tasks
`[[3, 0, 4], [4, 0, 2]]`, first fit gives `[0, 4]` and best fit gives `[0, 0]`.
The [shared scheduler](../../select/py/extend/10-heap/09-first-fit-scheduler.py)
uses a different field order. Here tasks are `[cpu_need, start, duration]`.

For 02, the time window is a practice reconstruction. If the prompt counts readings,
use [LC 239](../../select/py/extend/03-sliding-window/04-sliding-window-max.py).
If it asks for the next warmer day, use [LC 739](../../select/py/must/05-stack/03-daily-temperatures.py).

## Extend · specialty drills

| Rank | Drill | What changes | Follow-up to rehearse |
|---|---|---|---|
| 05 | [Fuel grid](ref/extend/05-fuel-grid.py) | [SDE screen, Apr 2026](https://www.1point3acres.com/bbs/thread-1172146-1-1.html). Pay entry costs, burn fuel on every move and refill at chargers. | The interviewer asked about huge tanks. Explain the cap and dominance rule. |
| 06 | [Interview slots](ref/extend/06-interview-slots.py) | [Phone screen, May 2022](https://leetcode.com/discuss/post/2064796/tiktok-phone-interview-schedule/). Maximize bookings by moving an earlier assignment. | Explain when two different start times can still conflict. |

**3D DP drill for 05.** The report describes three state dimensions. With four-way
movement and nonnegative costs, solve the cyclic graph with Dijkstra. Restrict moves
to right and down for the practice follow-up. Now fill `dp[row][col][fuel]` in row
order. Compare with [LC 1293](../../select/py/extend/09-advanced-graphs/03-grid-obstacles-elimination.py),
where each step has equal cost and the budget pays only for obstacles.

**Slot assumption for 06.** The report gives intervals and a duration. The solution
assumes aligned slots. For arbitrary starts, overlapping bookings on the same host
can conflict even when their start times differ.
