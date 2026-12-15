# Python code style for this repo

Source of truth for every `.py` file in this repo (`select/py/`, `company/*/ref/`). Read it
before writing or editing Python. Where a company README, an older file or a skill says
something else, this file wins; fix an old file when you touch it. C++ / C code follows
`STYLE_CPP.md`. Repo organisation (where files go, tiers, numbering) is in `AGENTS.md`.

## Repo rules (on top of the interview style below)

- **C++ parity.** The Python is a drop-in for C++ (2026-12-09): every line translates one
  to one, so a solution can be retyped in C++ for a quant or systems round. Details in
  "C++ parity" below; whatever an interview tests is written by hand.
- **Header comment.** Title line `# NN · Title (source, difficulty) — technique`, the
  problem in 1-3 lines, then `# clarify:` with one point per line, written
  `# <question> -> <answer or assumption>`.
- **Above each solution:** `# core idea:` in one or two lines, then `# T: O(..), S: O(..)`
  (explain only an unusual bound). A file has a second solution only when the mother
  problem has several standard named techniques (`# solution k: <name>; <when to use>`).
- **Follow-ups.** Put all variants after the bare `main()` call. In `select/py/`,
  give each implemented variant a `follow-up N` section with its one-line idea and
  complete code. Write the algorithm in the entry function instead of forwarding the
  whole problem to another solution. No separate tests for follow-ups. Reserve the
  closing `# follow-up:` list for remaining ideas, keeping their original numbers.
  Omit the list when all variants have code.
- **Multi-part files:** one section per part, `# ==================== (k) ====================`,
  a 1-2 line recap, helpers, then the core solution; tests in their own
  `# ==================== tests ====================` section.
- **Tests.** `def main()` and a bare `main()` call are always there. Inside: `test(label,
  ..., want)` printing `label PASS` / `label FAIL` for a small exact answer; plain
  `print(label, result)` when a `want` would need sorting or a normalize helper, is long
  or random, or for a design class called step by step (the label says what to expect:
  `print("evicted-2", cache.get(2))`). Company `ref/` files cover every `clarify:` point
  and branch, each with the smallest input; only the base version (part 1) is tested.
- **Union-find:** always two free functions over `parent` and `size`: `find(parent, x)`
  with path halving, and `unite(parent, size, a, b)` (union by size, returns False when
  already one set). Never inline the union, never `parent` alone.
- **Binary search:** use `lo`, `hi` and `mid` for every binary search, including
  helpers and follow-ups. For the `[lo, hi)` lower bound template, start with
  `hi = len(nums)`. Set `lo = mid + 1` when mid is too small. Check the result
  against `len(nums)` before reading it.
- **Names:** adjacency list `graph` with a comment on what an edge means; `cur` / `nxt`
  in BFS / DFS; short names (`n`, `res`, `count`, `heap`, `order`); grid moves in a module
  constant `DIRS`. Use `left` and `right` for two pointers and sliding windows. Shorten
  to `l`, `r`, `cl`, `cr` when that improves readability.
- **Lines <= 90 columns.** A trailing comment that does not fit goes on its own line
  above the code.
- **Check** = `python3 -B file.py` and report only failures.

## Interview style (from the python-interview-style skill)

Write what a person could actually type in a live interview: plain statements, one step
per line, logic that reads top to bottom. Rules follow PEP 8 and the Google Python Style
Guide ("okay for simple cases", "use loops instead when things get more complicated",
"avoid power features"). Readability beats cleverness every time.

### C++ parity

The Python is a drop-in for C++: every line should translate one to one, so the same
solution can be retyped in C++ when a round asks for it (quant, systems).

- Containers map 1:1: list -> vector, dict / defaultdict / Counter -> unordered_map,
  set -> unordered_set, deque -> deque, heapq -> priority_queue (min-heap; negate or a
  comparator for max), `sorted` / `.sort` with a key -> sort with a comparator, a record
  class -> struct.
- Whatever an interview tests is written by hand: binary search (no `bisect` /
  `insort`), top-k (a size-k heap or a sort; no `nsmallest` / `nlargest` /
  `most_common`), argmax with a tie rule (no `list.index(max(...))`), LRU / LFU recency
  (dict + doubly linked list; `OrderedDict` only in a follow-up that asks for the
  library), memo as a dict or list (no `@cache`), no `itertools` / `functools`.
- Loops look like C++ loops: `for i in range(n)` when the idx matters; no generators /
  `yield`, no comprehension that carries logic, no slicing to drive the algorithm (a
  copy or `s[::-1]` of a whole str is fine).
- Numbers: say where C++ differs: overflow (long long when sums or products can pass
  2^31), `//` and `%` floor on negatives while C++ truncates, `float("inf")` -> INT_MAX /
  LLONG_MAX or a sentinel.
- Text parsing may use `split` / `strip`; the C++ version is a plain char loop (no
  `<sstream>`).

### File layout

- One runnable file: header comment, imports, constants, record classes, helpers, the
  entry function, `test(...)` when used, `main()`, then a bare `main()` call before
  any follow-ups. `def main()` and the `main()` call are always there.
- Header comment = the full problem recap (input / output formats and every rule), so the
  original statement is never needed. Say explicitly when a rule is an assumption.
- Entry point = the platform's exact name and signature, in the platform's own shape:
  a plain function stays a plain function (`def process_events(events,
  surcharge_rates)`, state in local variables, no wrapper class); a given
  `class Solution` method (`scheduleDeploymentWindows(self, part, inputCsv)`) stays that
  method.
- Comment above each main function: the approach and `T: O(...), S: O(...)` as a rough
  upper bound explainable in a sentence (graphs in V+E).
- Comment what each key dict / set / heap / list stores, e.g.
  `# charges[charge_id] = what the charge took from cards and the credit card`.
- Small classes only for records (`Card`, `Charge`); set every field at the top of
  `__init__`. Module constants (`NEVER = float("inf")`, `WEEK = 10080`) at the top of the
  file; class constants at the top of the class.

### Algorithm problems (LeetCode-style)

- Recursion lives inside the entry function. DFS, backtracking and memoized recursion
  are a nested `def dfs(...)` (or `backtrack`) in the entry function: it reads the inputs
  and appends to the result through the closure, and takes as parameters only what
  changes per call (`i`, `node`, `remaining`). Google style: nested functions are "fine
  when used to close over a local variable". Never keep recursion state in `self.x` or a
  global.

```python
def subsets(nums):
    res = []
    # nums picked so far on the cur branch
    path = []

    def dfs(i):
        if i == len(nums):
            res.append(path[:])
            return
        path.append(nums[i])
        dfs(i + 1)
        path.pop()
        dfs(i + 1)

    dfs(0)
    return res
```

- `nonlocal` only when the nested function rebinds a name (`count += 1`,
  `best = max(best, x)`); appending to a list or setting a dict key needs none.
- Save a copy of the path (`res.append(path[:])`), never the list itself.
- Memo: a `memo = {}` dict in the entry function, read and written by the nested `dfs`.
  Use a list instead when the states are small ints (a C++ vector). No `@cache`: it has
  no C++ counterpart.
- Recursion depth: Python stops at about 1000 frames. For a long chain, a big grid or a
  large graph use an explicit stack or BFS, or say `sys.setrecursionlimit`.
- Top-level helpers only for pure pieces with a meaning of their own
  (`lower_bound(nums, x)`, `matches(a, b)`, `fits(word, board)`) and for the multi-part
  extension points below.
- Standard library: `collections` (`deque`, `Counter`, `defaultdict`), `heapq`, `math`,
  `random`. `defaultdict(list)` for adjacency lists and grouping, `Counter` for counts.
  Everything else under "C++ parity" is written by hand.
- Grids: a module constant `DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]`, bounds as
  `0 <= nr < m and 0 <= nc < n`. Use `m = len(matrix)` and `n = len(matrix[0])`,
  one assignment per line. For a square matrix a single `n` suffices. Say whether the
  input grid is changed (visited marked in place) or copied.
- No template given (practice files, CoderPad): a plain snake_case function. A platform
  template (`class Solution`, type hints) is kept as given; otherwise no type hints.

### Multi-part problems ("build a small system" OAs)

One solution edited in place the way it is in the real OA. Helpers are fine, but once a
function is written, a later part must never need to rewrite it: a later part inserts
lines, adds an `elif` branch, or fills in a stub helper's body. Never split by part: no
`class Part2(Part1)`, no `parse1` / `parse2`, no per-part copies of a function.

### Designing Part 1

Usually the later parts are not visible yet; good structure alone has to absorb them. A
reference write-up of the problem, if one exists, is only a hint and never replaces this
design.

1. Read the intro for named future features (e.g. "each part introduces gift card
   expiration, regional surcharges, refunds") and the full input schema, which often
   already lists later-part fields and event types.
2. Give each named feature an extension point in Part 1:
   - a stub helper with the trivial Part 1 behavior, called from the main flow -
     `spend_order(cards, t)` just filters `balance > 0`, `credit_amount(rest, zip,
     rates)` just returns `rest`; the later part fills in the helper's body;
   - route each kind of state change or check through one small helper (`mark()`,
     `allowed()`) so a new rule is one added branch inside it;
   - the main loop dispatches with `if` / `elif` per event type and a final `else`
     returning the default (`""`), so a new event type is one new `elif`;
   - record every transaction when it happens (`charges[charge_id] = Charge(...)`) with
     what a later event would need (customer, amounts, what it used), since later events
     often carry only the id.
3. Store every field the schema lists, even ones Part 1 never reads (`valid_before`).
4. Read fields by index (`fields = line.split(",")`, `fields[2]`) so a new column slots
   in without touching the old parsing; normalize the input once (a cleaned `rows` list)
   so a later header row is just `rows = rows[1:]`.
5. Keep the pipeline in clear steps (parse -> compute -> output) ending in one plain
   `return result` that a later filter / formatting step can extend.
6. A later-part parameter gets a no-op default on the earlier path (no header ->
   `earliest = 0`, `k = WEEK`; missing column -> `offset = 0`; no expiration -> `NEVER`),
   so one code path serves every part.
7. Header recap: Part 1 rules, then "Parts 2-N - not shown yet; the intro names ...",
   then a short "Design notes" block naming each extension point. Rewrite the recap as
   parts arrive.
8. Part 1 code is complete and runnable on its own.

### Delivering each later part

1. Numbered changes, each with its exact location ("at the top, above `NEVER`", "in
   `credit_amount()`, replace `return rest` with", "insert after `out.append(result)`,
   before `else:`"), then the one new test for `main()`.
2. Say how many original lines changed; it should be zero, one or two. If a function
   would need several of its lines rewritten, the earlier design was wrong - say so and
   fix the design.
3. One short list of what the new test covers, then any unconfirmed assumption (e.g.
   how "no expiration" appears in the input) with a pointer on what to check if a hidden
   case fails.
4. Before sending: apply the changes, run every part's tests plus every visible
   statement / platform example, and check lines <= 90 columns.
5. After the last part, also send the merged file (all parts, recap updated, statement
   examples left out).

### Statements

- One assignment per line. Tuple assignment only to unpack one sequence
  (`zips, rate_text = entry.split(":")`, `for card_id, take in used`) or to swap. Never
  `a, b = f(x), g(y)`; never `a = b = 0`.
- Dispatch commands with a plain `if` / `elif` on the command name. No tables of bound
  methods, no `getattr`, no `f(*parts[1:])`.
- Conditional expressions only for trivial values (`"PASS" if ok else "FAIL"`). Never as a
  call argument or with a non-trivial branch; write the full `if` / `else`.
- Comprehensions only when simple: one `for`, at most one short filter, fits on one line.
  Otherwise a loop. No generator passed into `sorted(...)` across several lines.
- No lambda except a one-line sort key. No `map`, no `{**d}` merges, no `x = a or b`
  value tricks, no walrus, no boolean-equality tricks like `(p is None) == (...)`, no
  nested `defaultdict(lambda: ...)` (a plain `defaultdict(list)` or `Counter` is fine).
- Parse explicitly: `amount = int(fields[4])` on its own line rather than
  `a, b = map(int, fields[3:5])`.
- Blank lines separate logical sections inside a function. In an `if` / `elif` chain whose
  branches are longer than one line, put a blank line between branches.
- Comments explain intent ("output lists cards by card_id, not by spend order"), never
  restate the code. Put them above the line, not trailing, when the line would get long.
- Lines <= 90 columns.
- Comment wording: write short words in full (`with`, `without`; never `w/`,
  `w/o`), and abbreviate long common words: `num`, `str`, `init`, `idx`, `len`,
  `prev`, `cur`, `max`, `min`. Problem titles keep their official wording.

### Numbers

- Money in integer cents; parse decimals by hand (`whole, _, frac = s.partition(".")`);
  use `Fraction` for exact rates (`rest + int(rest * Fraction("0.05"))`), since a float
  product can land at 499.999... and truncate a cent. No floats for money.
- Python's `round()` rounds half to even (`round(0.5) == 0`); write `int(x + 0.5)` for half
  up on non-negative values.
- Keep totals scaled (e.g. x30 for 30-day proration) and floor once at the end.

### Tests

- `test(label, input..., want)` calls the entry point (with the `part` argument when the
  platform has one) and prints only the label and PASS / FAIL:
  `print(label, "PASS" if ok else "FAIL")`. No "got x, expected y". Use it when the
  answer is a small exact value.
- Plain `print(label, result)` instead, with no `test` helper, when a `want` would need
  sorting or a normalize helper to compare (groups, subsets, permutations, any-order
  lists), is long or random, or the file is a design class called step by step. The
  label then says what to expect: `print("evicted-2", cache.get(2))`,
  `print("prefix-not-a-word", trie.search("app"))`.
- An input a later part introduces becomes a trailing test parameter with a default
  (`def test(label, events, want, rates=())`), so earlier tests stay unchanged.
- Single problems (LeetCode-style, reference files): no cap on the num of tests. Cover
  every `clarify:` point and every branch, each with the smallest input that shows it
  (`test("dup", ["a", "a"], ["", ""])`). Only the base version (part 1) is tested;
  later parts and follow-ups are code only.
- Multi-part OAs delivered part by part: one hand-made test per part, covering as many of
  that part's rules as possible (priority, tie-break, boundary, the default path).
- Simplest shapes with domain-meaningful values (`alice`, `ga`, zip `10001`). Never copy
  the statement's examples into the file - run them separately.
- Labels short, words joined with `-` (`dup`, `empty`, `tie-smallest`); prefixed `p1-`,
  `p2-` only in a multi-part OA. No comments on individual test cases.
- Minimal: implement only what each part requires.

### Follow-ups

Every follow-up, in the file and in chat, is a numbered one-liner
`N. <variant> -> <what changes>`: name the data structure, formula or index
expression that changes, in the fewest words.

```python
# follow-up:
# 1. letter for a given '_' -> one more dimension: pos_cnt[i][letter] += 1
# 2. board after guessing c -> dict pattern ("_pp__") -> num of fitting words
# 3. min worst-case candidates -> minimax: per letter, pattern -> count; min of max group
```

- One line each, <= 90 columns; no continuation lines, no paragraphs. An idea
  that needs more is its own solution, written only when asked.
- In chat, list follow-ups the same way: a numbered list of one-liners, then
  code only for the one the person asks about.
- The block sits at the end of the file, after the `main()` call.

### Example (shape only)

Part 1 leaves `credit_amount()` as a stub on the main path:

```python
# What the credit card pays for the part the gift cards did not cover.
def credit_amount(rest, zip_code, surcharge_rates):
    return rest
```

Part 3, change 2 - in `credit_amount()`, replace `return rest` with the surcharge lookup
(the main flow is untouched):

```python
    # rate of the inclusive zip range containing zip_code, 0 if none
    rate = Fraction(0)
    for entry in surcharge_rates:
        zips, rate_text = entry.split(":")
        start, end = zips.split("-")
        if int(start) <= int(zip_code) <= int(end):
            rate = Fraction(rate_text)
    # the statement guarantees rest * rate is a whole number of cents
    return rest + int(rest * rate)
```

Part 4 - a new event type is one new branch, using the record Part 1 already kept:

```python
        elif kind == "REFUND":
            charge = charges[fields[2]]
            ...
```
