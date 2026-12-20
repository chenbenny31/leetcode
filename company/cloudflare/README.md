# Cloudflare — prep guide for agents

Read this before helping Siyue prep for Cloudflare. It is the only md in this company folder.

## Argo panel · Monday, December 21, 2026 · Pacific time

| Time | Round | Interviewers | Rehearsal |
|---|---|---|---|
| 10:00–11:15 | Systems Design | Anjali Menon, Sarah Sanders | Extend an existing edge logging pipeline. Trace two acknowledgments and a WAN outage. |
| 11:30–12:45 | Programming | Braden Ehrat, Spencer Wilson | Pair in Go. Agree on the window, implement the limiter and test overlapping rules. |
| 13:00–13:45 | Product Manager | Ash Pallarito | Explain a user decision, then decide whether to roll back a regional regression. |

The Python screen and Dec 18 Orange Cloud (06:00–06:30 PT) are complete.
Use Go on the local machine with screen sharing. The portal allows Go or Rust.
Keep both 15-minute breaks free. The [panel notes](../../../interview/jd/cloudflare.md#panel)
link to the interviewers, reports and three-hour plan in the sibling interview folder.

**Start with [06 fixed-window limiter](ref/onsite-go/06-fixed-window-limiter.go)**.
Use [02](ref/onsite-go/02-rule-rate-limiter.go) to rehearse the change to a sliding
window. Then try [03 hit counter](ref/onsite-go/03-hit-counter.go) and
[04 LRU](ref/onsite-go/04-lru-cache.go). The [Go table](#onsite-go) distinguishes
reported prompts from practice choices. The Python bank remains screen reference.

## What we know

- Full JD and current status: `~/Code/interview/jd/cloudflare.md`.
- Role: Software Engineer, Network Performance & Reliability (Argo), Austin (hybrid). Argo
  makes connectivity more reliable than the Internet itself for CDN, Spectrum, Magic Transit,
  Workers, R2, WARP. Stack: Rust, Go, Linux networking, ClickHouse, PostgreSQL, Grafana, K8s.
  Run-what-you-build on-call. AI tools are expected in the workflow.
- Reported coding (Interview Query, LeetCode discuss, Glassdoor): LRU cache, a live ring
  buffer, extending a rate-limit method, flattening a nested array, parsing-heavy
  HackerRank-style problems, pair programming on a feature.
- Problem shape to expect: a networking / edge story that reduces to one data structure
  (LRU with bytes, ring buffer, token bucket, trie for prefixes, ordered map of intervals,
  consistent hashing, Dijkstra for routing).
- Fundamentals next to coding: L3/L4 (IP, routing, BGP and anycast basics, TCP handshake,
  congestion control, retransmission, UDP), HTTP/1.1 vs 2 vs 3 (QUIC), TLS handshake, CDN
  caching and cache keys, DNS, latency vs throughput, percentiles, monitoring and alerting.

- HM call 2026-11-16. Coding screen 2026-12-08 with Manuel Olguín Muñoz.
  The task was a ring buffer followed by thread safety. The Go implementation
  is [01](ref/onsite-go/01-ring-buffer.go).
- Reported coding problems, updated 2026-12-03 (PracHub bank, Interview Query, LeetCode
  discuss, Glassdoor): a rule-based rate limiter (`isRateLimited` over client IP,
  method, path, user id, tenant id; onsite), a thread-safe circular queue with unit
  tests, an LRU cache, requests per domain from a log file, top 10 URLs by rolling
  requests per second from Apache logs, the fewest CIDR blocks covering an IPv4 range
  (LC 751), the edge to remove so a graph is a tree again (LC 684), flattening a nested
  array. Some screens run on HackerRank and make you parse stdin yourself.
- Channel sweep, 2026-12-04. Read: PracHub guide and bank, Interview Query, Dataford
  (systems + software), SpaceComplexity, techinterview.org, TechScreen, ShadeCoder
  (quotes Taro), a LockedIn AI snapshot (2026-09, low trust). Extra items from those
  guides, not in `must/`: a modified LRU on HackerRank where parsing the input took
  the time (Interview Query); merge intervals (snapshot); problem types the guides
  repeat: a per-key sliding-window limiter, an HTTP request parser fed in chunks, a
  cache with TTL, longest prefix match, top-K over a stream. Two guides say Python is
  accepted and the language is the candidate's choice in the pair-programming round.
- Second sweep, 2026-12-04 evening, through his logged-in Chrome. **1point3acres**:
  the Cloudflare company page, both pages (39 posts, 2021-2026); every post about a
  technical round opened. **LeetCode discuss**: the Cloudflare tag (9 posts) and the
  replies. **Glassdoor**: only the first 5 of 913 reports show; the rest need a
  contribution from his account. **Blind**: not signed in, search returns nothing
  useful. What the two readable channels report, newest first:
  - Phone / tech screens: LC 622 circular queue "with a change" (2025-12 senior; 2024
    phone screen; a 2025-03 LeetCode reply says "implement a ring buffer") — the most
    repeated screen problem. LC 207 as the coded medium plus LC 23 talked through only
    (2025-12). A key-value store whose values are encrypted with a password, search
    allowed (2025-12). Fewest partitions to hold the data (2025-05, the same report on
    both sites). 3Sum extended to 4Sum (2024-07). Counts of intervals covering each
    query time, times up to 1e9 (2024-05). One easy array problem, not named
    (2025-03). LC 227 (2022).
  - Onsite coding: the rule-based rate limiter, three reports (2024-07 with the
    `isRateLimited(ip, method, path, userId, tenantId)` signature and four cases:
    global, per path, user + path, user + path + tenant; 2025-09 and 2026-01 with
    rules that filter on first name, last name, IP, country, output = blocked or
    not). LC 362 hit counter with follow-ups (2025). LC 146 (2024). An OOD pair
    programming round with two systems engineers, statement changed as it went (2024
    intern).
  - Concept questions in first rounds (2021-2025, asked again and again): what
    happens after you type a URL; how the browser finds its DNS server; how a packet
    gets from the client to the server; TCP vs UDP; HTTP vs HTTPS; thread vs process;
    a memory page; a system call; a web server answers 429, how do you debug it, and
    500. 30-second answers to all of these, plus one opener per reported system
    design: `~/Code/interview/bagu/CLOUDFLARE_BASICS.md`.
  - System design seen: logs from edge data centers to a core database (average 1
    minute, max 15, encrypted, on-premises only), a load balancer for HTTPS, a CDN
    cache, a URL shortener, a distributed key-value store, design Twitter.
  - Process notes: some teams have no coding round at all; several rounds end the
    process on one failure; teams use Go, Rust or C++, and one candidate wrote C++.

## Systems design · encrypted edge logs

For the [75-minute drill](../../../interview/bagu/CF_SD.md#cf-2), start with existing
edge logs and add centralized queries on premises. The [detailed report](https://leetcode.com/discuss/post/6796944/cloudflare-software-engineer-interview-o-yju9/)
gives a one-minute average and 15-minute maximum. Ask where the clock stops.
Practice measuring time to query. Return the edge ACK after durable replication,
commit the consumer offset after the database write and expect replay between them.
A site isolated for 20 minutes needs another path to meet the 15-minute bound.

### Alternate practice assumptions

Clarify volume, acceptable data loss, latency, regions, query patterns and the
decryption boundary. The earlier on-premises report above and this practice SLA
are separate scenarios. At 10 TB/day across 100 sites, budget about 116 MB/s total
before bursts and replication. Five minutes of average traffic is about 35 GB.

1. **At the edge**, assign each batch a site and sequence number. Append to a
   durable spool. Replicate to another failure domain before acknowledging if the
   SLA covers total site loss. A local disk alone cannot meet that requirement.
2. **Trust boundary.** Encrypt each batch with a fresh data key using authenticated
   encryption. Wrap that key with the central recipient's public key. Include key
   version and authenticated batch identity. Use [mutual TLS](https://www.rfc-editor.org/rfc/rfc8446)
   for each hop. Relays and the durable queue see ciphertext. Only the authorized
   central processor can unwrap keys through KMS or an HSM. Retain prior key
   versions through the replay period and audit decrypt access.
3. **Delivery.** Acknowledge durable replication, retry with backoff and deduplicate
   by batch identity at the sink. Partition streams by site and shard. Scale readers
   on oldest backlog age. For hourly batch analytics, upload sealed objects and
   commit a manifest. Hourly delivery cannot meet a five-minute freshness goal.
4. **Failure drill.** Separate 99.99% ingest availability from delivery latency.
   Monitor end-to-end age, spool free space, missing sequences and decrypt failures.
   An isolated site needs an alternate link to keep a five-minute deadline.
   Replay buffered batches after recovery while reserving capacity for live traffic.

## Networking warm-up · ping and HTTPS

A successful [ICMP echo](https://www.rfc-editor.org/rfc/rfc792) leaves TCP 443
untested. From the affected client, connect to the intended service on 443 and
check the [TCP handshake](https://www.rfc-editor.org/rfc/rfc9293). A refusal and
a timeout are different failures. Then make an HTTPS request using the service
hostname to verify certificate identity and the expected application response.

## Folders

- `prep/` — his own hand-written solutions. Never create, edit or reformat files here.
- `ref/must/` — reference solutions for the reported problems: `NN-slug.py` for all
  fifteen (01, 03, 05-07 from the guides; 09-14 new from the 1point3acres / LeetCode
  sweep, newest report first; 15-18 reported LeetCode problems copied in from
  `select/py` and other company folders so this folder is complete on its own). No Go
  here: Go lives only in `onsite-go/`. Doing order: `STUDY_ORDER.md`.
- `ref/onsite-go/` — the only Go in this folder (2026-12-09: the other Go files were
  deleted; `git show 8f66624:company/cloudflare/ref/extend/go/<file>` prints one). Go
  versions for the pair-programming panel after the screen (2026-12-08): `01` ring
  buffer, `02` sliding-window rule limiter, `03` hit counter, `04` LRU, `05` KV store,
  `06` fixed-window rule limiter and optional `07` route cooldown. Each problem
  has its own `main`. Run one at a time with `go run 01-ring-buffer.go`, for example.
- `ref/extend/` — `02`, `04`, `08`, `19`: same family as a reported problem, but not
  reported themselves (audit 2026-12-06). The older C++ files (`ref/01`-`12`) were removed from disk on 2026-12-03
  (commit `c5f8f23`); `git show c5f8f23^:company/archive/cloudflare/ref/<file>` prints
  one.

## How to run a session

Use the [75-minute Go mock](../../../interview/coding/cloudflare_coding_round_notes.md#coding).
Spend 6 minutes clarifying the API, 11 on a global limit, 21 on filters and atomic
charging, 14 on table tests, 13 changing one constraint and 10 on trade-offs and
questions. Run `gofmt -l FILE.go`, `go vet FILE.go` and `go run FILE.go` individually.
Leave personal prep files untouched.

From `ref/onsite-go/`, run [06's tests](ref/onsite-go/06-fixed-window-limiter_test.go)
with the matching implementation. Other files have their own main and helpers.

```sh
go test -v 06-fixed-window-limiter.go 06-fixed-window-limiter_test.go
go test -race -count=3 06-fixed-window-limiter.go 06-fixed-window-limiter_test.go
```

## Code conventions

Repo-wide style: `STYLE_PY.md` / `STYLE_CPP.md` at the repo root; where this section differs, they win.

Python files follow the python-interview-style skill, as in `company/cisco/README.md`:
`# clarify:` one point per line, `# core idea:` and `# T: .., S: ..` above the main
class or function, a comment on what each dict / list / deque stores, `test(label, ...,
want)` or `check(label, ok)` printing `label PASS` / `label FAIL`, one test per clarify
point and branch, lines within 90 columns. A `# follow-up` line only when a report
names the follow-up (2026-12-07: only `11` has one). The Go files: `package main`, methods on a pointer receiver, `gofmt`.

## Problems

### Must — reported — `ref/must/`

| # | File | Source | Difficulty | Core DS / algorithm | What it tests | `prep/` |
|---|---|---|---|---|---|---|
| 01 | `01-ring-buffer.py` | PracHub's list only ("a thread-safe circular queue with unit tests") | Medium | fixed list + head + count, one lock | wraparound, full / empty, four writer threads | — |
| 03 | `03-rule-rate-limiter.py` | reported three times, onsite (1point3acres: filters, blocked or not; LeetCode: `isRateLimited` for four cases, at the end of the file) | Medium | deque of timestamps per rule | all filters must match; check all matched rules, then record; inclusive window | — |
| 05 | `05-requests-per-domain.py` | PracHub's list only (statement reconstructed) | Easy | parse + `Counter` + sort | host from a URL, bad lines, output order | — |
| 06 | `06-ip-range-to-cidr.py` | question bank (LC 751) | Medium | greedy on the lowest set bit | block must start on a multiple of its size; address 0; crossing an octet | — |
| 07 | `07-redundant-connection.py` | question bank (LC 684) | Medium | union-find, `find` / `unite` | first edge that joins two connected nodes; last such edge in input | — |
| 09 | `09-kv-store-encrypted.py` | 1point3acres 2025-12, tech screen | Medium | dict key → (hash of the cipher key, ciphertext); SHA-256 from hashlib, a stand-in for AES | wrong password vs missing key, salt per record, what the standard library has | — |
| 10 | `10-min-partitions.py` | 1point3acres + LeetCode 2025-05, phone screen | Easy | total, sort descending, greedy | seeing that only the total matters; no data; exact fill | — |
| 11 | `11-hit-counter.py` | 1point3acres + LeetCode 2025, onsite (LC 362) | Medium | deque of hit times | window edge at t - 300, many hits in one second | — |
| 12 | `12-three-sum-to-four-sum.py` | LeetCode 2024-07, phone screen (LC 15, 18) | Medium | sort, fix one value (two for 4Sum), two pointers | skipping repeats at each level, extending 3 to k | — |
| 13 | `13-interval-cover-count.py` | 1point3acres 2024-05, phone screen (statement reconstructed) | Medium | sorted starts and ends, `bisect_right` | half-open ends, times to 1e9, queries in any order | — |
| 14 | `14-basic-calculator-ii.py` | 1point3acres 2022, phone screen (LC 227) | Medium | total + current term, one pass | precedence without a stack, truncation toward zero | — |
| 15 | `15-circular-queue.py` | 1point3acres 2024 and 2025-12, LeetCode reply 2025-03, phone screens (LC 622 "with a change") | Medium | fixed list + head + count | full vs empty, wraparound; the likely changes are follow-ups 1-4 | — |
| 16 | `16-course-schedule.py` | 1point3acres 2025-12, phone screen (LC 207, coded) | Medium | Kahn's BFS on indegrees | cycle = a course never reaching indegree 0 | — |
| 17 | `17-merge-k-sorted-lists.py` | 1point3acres 2025-12, phone screen (LC 23, explained only) | Hard | min-heap of (val, list idx) | saying O(N log k) and why | — |
| 18 | `18-lru-cache.py` | 1point3acres 2024, onsite (LC 146) | Medium | dict + doubly linked list with sentinels | O(1) get / put, refresh on get and on put | — |
| 20 | `20-log-aggregator.py` | question bank (PracHub, Cloudflare only) | Medium | buffer list + storage list, indexes built at flush | backpressure = reject + count drops; queries see flushed logs only; insertion order | — |
| 21 | `21-credit-wallet.py` | question bank (PracHub) | Medium | dicts + one lock per wallet + id lock | check-and-deduct atomic, lock order, rejected calls use no id | — |
| 22 | `22-parse-logs-by-level.py` | question bank (PracHub) | Easy | `split(":", 2)` + `int` + sort | numeric not text order, huge timestamps, level word in the message | — |
| 23 | `23-reaching-points.py` | question bank (PracHub title only; LC 780 assumed) | Hard | walk back with `%` | why the larger coordinate was made last; the fixed-axis case | — |
| 24 | `24-make-array-continuous.py` | question bank (PracHub, LC 2009) | Hard | sorted uniques + two pointers | final range starts at an existing value; duplicates | — |

How solid each `must/` entry is (audit 2026-12-06):

- First-hand posts read in full on 1point3acres or LeetCode discuss: `03`, `09`, `10`,
  `11`, `12`, `13`, `14`, `15`, `16`, `17`, `18`. `13` is reconstructed from a
  two-line post, so its exact statement is a guess.
- From PracHub's collected prompts only (the site says candidates reported them;
  no date, no original post to read): `01` (the thread-safe version; a plain ring
  buffer is first-hand, see `15`), `05`, `06`, `07`. Three other PracHub entries
  (partitions, rule rate limiter, encrypted key-value store) match first-hand posts,
  so the list is probably real, but these four are unconfirmed.
- Added 2026-12-14 from PracHub's Cloudflare list: `20`-`24` (question bank, not
  first-hand). Network delay (LC 743) is on the same list: use
  `select/py/extend/09-advanced-graphs/01-network-delay.py`. Top 10 URLs by rolling
  requests per second is `05`'s `RollingTop`.
- Seen in the sources and not written up: Interview Query's unattributed table (longest
  increasing subsequence, merge sorted lists, common prefix, a text editor with OOP).

Cut to the reports on 2026-12-07 (he asked: the files had overshot). The earlier
versions, with every guessed follow-up implemented, are in `_to_delete/cloudflare_must_20261207/`.

- **What a phone / coding screen actually asked** (first-hand posts): `15` circular
  queue (LC 622 with an unnamed change), `16` course schedule coded plus `17` merge k
  lists explained only, `10` partitions (easy), `12` 3Sum then 4Sum, `13` interval
  counts, `14` calculator II, and one unnamed easy array problem. All are standard
  easy-to-medium LeetCode: the level to expect in the first coding round.
- **Onsite coding, not screens**: `03` rule rate limiter, `11` hit counter, `18` LRU.
  `09` was a later tech screen for an experienced hire, with search and AI-written hash
  and cipher functions allowed.
- **Follow-ups the reports name, all of them**: the rate limiter's four cases (`03`,
  end of file), "follow-up questions" on the hit counter without saying which (`11`
  keeps LC 362's own follow-up), 3Sum extended to 4Sum (`12`), brute force then
  faster (`13`), O(1) extra space after a hint (`10`, now the base solution), and an
  unnamed change to LC 622 (`15`). No report mentions concurrency or concept
  questions in a coding round; those came up in hiring-manager calls.

<a id="onsite-go"></a>

### Onsite Go — `ref/onsite-go/` (2026-12-18)

Use Go 1.24+ for the standard-library [PBKDF2](https://pkg.go.dev/crypto/pbkdf2)
and [AES-GCM with automatic nonces](https://pkg.go.dev/crypto/cipher#NewGCMWithRandomNonce)
in 05. Its [password work factor](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)
is 600,000 iterations. No external packages are required.

| File | Problem | Why it is here |
|---|---|---|
| [06](ref/onsite-go/06-fixed-window-limiter.go) | Fixed windows, shared or per IP, `Allow` returns true to admit | [Filters](https://www.1point3acres.com/bbs/thread-1161981-1-1.html) and [block decisions](https://www.1point3acres.com/bbs/thread-1145863-1-1.html) were reported. Window and charging rules are practice assumptions. |
| [02](ref/onsite-go/02-rule-rate-limiter.go) | Inclusive sliding window, arbitrary key fields, `IsRateLimited` returns true to block | [Global → path → user + path → tenant + user + path](https://leetcode.com/discuss/post/6396271/Cloudflare-interview-experience/) |
| [03](ref/onsite-go/03-hit-counter.go) | LC 362 queue, then a 300-slot counter | [Onsite report](https://leetcode.com/discuss/post/6796944/cloudflare-software-engineer-interview-o-yju9/). The slot follow-up is for practice. |
| [04](ref/onsite-go/04-lru-cache.go) | LC 146, map and `container/list`, refresh on read or update | [Go LRU pairing report](https://www.interviewquery.com/guides/cloudflare-software-engineer/experiences/4854) |
| [01](ref/onsite-go/01-ring-buffer.go) | Ring buffer with greedy `Write`, `Read(n)` and a mutex | Manuel's Dec 8 screen. Warm up with wraparound and thread safety. |
| [05](ref/onsite-go/05-kv-store.go) | Multi-user encrypted KV with injectable KDF and cipher, login, put/get/delete/list | Screen family (must/09), extended for pairing |
| [07](ref/onsite-go/07-route-cooldown.go) | First eligible route, cooldown per origin and route | Optional [Argo simulation](../../../interview/coding/cloudflare_coding_round_notes.md#route). The 30-second timer is a practice choice. |

**Window check.** With a limit of one, W = 10 and a hit at t = 0, 06 allows
another at t = 10. In 02, t = 0 still counts at t = 10 and expires at t = 11.
In 03, a hit at t = 1 counts at t = 300 and expires at t = 301.

**Overlap check.** Give all US traffic two requests and Ben one per IP. Reject
Ben's second request from IP a, then admit him from IP b. The rejected request
must leave the shared quota intact. The concurrent test checks seven admissions
from 100 attempts at the same timestamp. Processing time must be nondecreasing.

The [November report](https://www.interviewquery.com/guides/cloudflare-software-engineer/experiences/40253)
describes a 60-minute limiter round. The [Go LRU report](https://www.interviewquery.com/guides/cloudflare-software-engineer/experiences/4854)
describes 75 minutes of pairing and 60 of design. The reports do not confirm
both 75-minute Argo rounds or their prompts. Only 01 has a thread-safety
follow-up from our own screen.

### Extend — not reported, same family — `ref/extend/`

Moved out of `must/` on 2026-12-06 because the reports do not back the exact problem.
File numbers kept so the old references still point at the same problem.

| # | File | Why it is not `must/` | Difficulty | Core DS / algorithm | What it tests | `prep/` |
|---|---|---|---|---|---|---|
| 02 | `02-lru-bytes.py` | LRU is reported (`must/18`); "modified" / "memory-layered" is all the reports say, the byte budget is our guess | Medium | dict + doubly linked list, byte budget | evict several, update resizes, oversized object skipped | — |
| 04 | `04-token-bucket.py` | one report says "a rate-limit style method"; the token bucket is our pick | Medium | dict client → bucket, lazy refill | refill math, cap at burst, per-client buckets | — |
| 08 | `08-flatten-nested-list.py` | Interview Query's featured practice question, not a candidate report | Easy | nested `dfs`, then an explicit stack | empty lists, depth limit of recursion | — |
| 19 | [19-edge-logger.py](ref/extend/19-edge-logger.py) | LC 359 tag with a practice tenant key | Easy | FIFO + active set | reclaim idle keys and allow a repeat exactly at expiry | — |

**Python screen reference.** See the [reported rule limiter](ref/must/03-rule-rate-limiter.py)
and [hit counter](ref/must/11-hit-counter.py), plus **extend/19**. The
[limiter report](https://leetcode.com/discuss/post/6396271/Cloudflare-interview-experience/)
uses several request fields. The [hit counter report](https://leetcode.com/discuss/post/6796944/cloudflare-software-engineer-interview-o-yju9/)
covers window counts. The new [LC 359](https://leetcode.com/problems/logger-rate-limiter/)
drill combines a per-tenant key with expiry of idle messages. That combination is
a practice variant. Explain why ignoring a duplicate leaves its deadline unchanged.

15-18 are copies (same code as `company/cisco/ref/extend/16`, `select/py/must/08-graphs/02`,
`company/moveworks/ref/must/16`, `select/py/must/14-design/01`) with Cloudflare headers.

Idea only: top 10 URLs by rolling requests per second from Apache logs → per-URL deque
of timestamps, drop the ones older than the window, then `most_common(10)`. The JD-derived problems of the old table (Dijkstra route, longest
prefix match, TCP reassembly, consistent hashing) are not ported; `select/py` covers
Dijkstra and tries.

### Old C++ table (index only, files not on disk)



| # | `ref/` file | Source | Difficulty | Core DS / algorithm | What it tests | `prep/` |
|---|---|---|---|---|---|---|
| 01 | `01-ring-buffer-rtt.cpp` | reported | Easy | circular array + running sum | wraparound overwrite, O(1) average via running sum | — |
| 02 | `02-edge-lru-bytes.cpp` | reported | Medium | list + hash map LRU, byte budget | multi-evict by bytes, update resize, oversized skip | — |
| 03 | `03-token-bucket-limiter.cpp` | reported | Medium | hash map client -> tokens, lazy refill | refill math, burst cap, per-client isolation | — |
| 04 | `04-argo-lowest-latency-route.cpp` | JD | Medium | Dijkstra min-heap + parent array | weighted shortest path plus path reconstruction | — |
| 05 | `05-longest-prefix-match.cpp` | JD | Medium | binary trie on IPv4 bits | CIDR parsing, bit walk, longest match fallback | — |
| 06 | `06-tcp-reassembly.cpp` | JD | Medium | ordered map interval merge | out-of-order, overlap, dup segments, contiguous pointer | — |
| 07 | `07-origin-health-hysteresis.cpp` | JD | Easy | streak counters + ordered set | hysteresis streak resets, lowest healthy via set | — |
| 08 | `08-consistent-hash-ring.cpp` | JD | Medium | ordered map + lower_bound, virtual nodes | ring lookup, wraparound, add/remove virtual nodes | — |
| 09 | `09-sliding-latency-percentile.cpp` | JD | Medium | queue + multiset sliding window | nearest-rank math, expiry, erase one duplicate | — |
| 10 | `10-multi-field-rate-limiter.cpp` | reported | Medium | deque per rule, sliding-window log | AND-match on field subsets, inclusive window, check all then record all | — |
| 11 | `11-stack-with-increment.cpp` | LC tag (1381) | Medium | vector stack; lazy inc[] passed down on pop | bottom-k loop first, O(1) lazy add as the follow-up | — |
| 12 | `12-reaching-points.cpp` | LC tag (780) | Hard | work backward, subtraction -> modulo | unique parent backward, gcd-style %, multiple check at the start | — |

## LeetCode company tag — 11 questions reviewed 2026-12-13

| LC | Where to practice |
|---|---|
| 15, 18 | [3Sum to 4Sum](ref/must/12-three-sum-to-four-sum.py) |
| 622, 362 | [Circular queue](ref/must/15-circular-queue.py), [hit counter](ref/must/11-hit-counter.py) |
| 146, 23, 207 | [LRU](ref/must/18-lru-cache.py), [merge k lists](ref/must/17-merge-k-sorted-lists.py), [course schedule](ref/must/16-course-schedule.py) |
| 359 | [Edge logger](ref/extend/19-edge-logger.py) |
| 1381 | [Min Stack follow-up 4](../../select/py/extend/05-stack/09-min-stack.py) already implements lazy increments. |
| 200 | [Number of Islands](../../select/py/must/08-graphs/01-number-of-islands.py) |
| 780 | Reaching Points stays out of the drill set. Hard, tag only, no verified live variant. |

Related generic patterns in `select/`: 14-design/01 lru-cache, 14-design/02 circular-queue,
14-design/03 hit-counter, 09-advanced-graphs/01 network-delay, 15-trie/01 implement-trie,
11-intervals-greedy/01 merge-intervals, 14-design/10 flatten-nested-iterator (the reported
"flatten a nested array").

Sources: Interview Query Cloudflare SWE guide; LeetCode discuss posts 7396827, 6796944,
6396271, 5225585, 7901539; 1point3acres threads 1157798, 1158486, 1158160, 1161981,
1145863, 1135156, 1101182, 1067015, 1073751, 1018125, 954473, 736459; the first page
of Glassdoor's Cloudflare interview reviews; LeetCode Cloudflare company tag (more
than six months).
