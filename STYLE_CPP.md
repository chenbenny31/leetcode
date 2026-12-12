# C++ / C code style for this repo

Source of truth for every `.cpp` / `.c` file in this repo (`select/cpp/`, `company/*/ref/`,
C-style files such as `company/cisco/ref/must/02`). Read it before writing or editing
C++ or C. Where a company README, an older file or a skill says something else, this
file wins; fix an old file when you touch it. Python follows `STYLE_PY.md` (written so it
translates to the C++ below). Repo organisation is in `AGENTS.md`.

## Repo rules (on top of the interview style below)

- **Header comment.** Title line `// NN · Title (source, difficulty) — technique`, the
  problem in 1-3 lines, then `// clarify:` with one point per line, written
  `// <question> -> <answer or assumption>`.
- **Above each solution:** `// core idea:` in one or two lines, then `// T: O(..), S: O(..)`.
  A second solution only when the mother problem has several standard named techniques.
- **Follow-ups:** a closing `// follow-up:` block of numbered one-liners
  `// N. <variant> -> <what changes>`.
- **Multi-part files:** `// ==================== (k) ====================` sections, then
  `// ==================== tests ====================`.
- **Tests.** `main` always runs the tests. `test(label, ..., want)` printing
  `label PASS` / `label FAIL` for a small exact answer; `cout << label << " " << result`
  when a `want` would need sorting or a normalize helper, or for a design class called
  step by step (the label says what to expect). Company `ref/` files cover every
  `clarify:` point and branch (this replaces the "2-4 cases" rule below there).
- **Union-find:** two free functions, `int find(vector<int>& parent, int x)` with path
  halving and `bool unite(vector<int>& parent, vector<int>& sz, int a, int b)` (union by
  size, false when already one group). Never inline the union, never `parent` alone.
- **Binary search:** `[lo, hi)` with `hi = n`, first branch `lo = mid + 1`; the result is
  in `[0, n]`, check `< n` before `nums[result]`.
- **C-style files** (pointers, bit registers, `malloc` / `free`, `memmove`, byte order):
  plain C inside the `.cpp`, no containers in the solutions; `1u << i` for masks.
- **Check** = `g++ -std=c++17 -Wall -Wextra -fsanitize=address,undefined file.cpp -o a && ./a`
  and report only failures.

## Interview style (from the cpp-live-interview-style skill)

Goal: code a candidate can type from memory in about 25 minutes, compile on
the first or second try, and defend line by line. Every rule below removes a
decision or a bug class during live coding. Where older files in the repo
or older habits (`static_cast<int>` on every size, vector-as-queue tricks,
assert-only tests) differ, these rules win; fix an old file when you touch it.

### Law 0: minimal implementation that satisfies the stated requirements

This rule overrides everything below.

- Present the **smallest implementation that satisfies every requirement in
  the problem statement**, the way a new-grad candidate would actually type
  it in the round.
- **Work from the problem statement only.** Ignore "insider tips", "what
  they are testing", and other commentary attached to a problem (often
  AI-generated); it never adds requirements.
- **Do not introduce machinery an interview is unlikely to test**, especially
  at NG level: hand-rolled Unicode/UTF-8 decoding, custom allocators, thread
  safety, production error handling, configurable policy frameworks,
  micro-optimizations. If the statement touches such a topic, satisfy it with
  the plain version in code and cover the production version in **one comment
  line or one spoken sentence** (e.g. "for user-facing Unicode, compare
  grapheme clusters with ICU instead of chars").
- Prefer the standard, well-known approach over a clever one when both meet
  the constraints. Among approaches that meet the constraints, pick the one
  that is easiest to follow line by line (e.g. prefix sums + binary search
  over a two-pointer with special-case branches or a mirroring trick).
- Follow-ups are separate functions or classes, shown only when asked for or
  explicitly part of the problem; the main solution never depends on them.

### Presenting a solution

When walking through a problem, use this order:
1. **What to clarify** with the interviewer before coding: input order and
   ranges (does it overflow int? how large is n?), duplicates / overlaps,
   empty and edge inputs, exactly what to return. A small table: the
   question, and the answer the statement gives or the assumption to state.
2. **Very concise derivation**: how the approach falls out of the problem —
   the key observation, the data structure and what it stores, why the
   complexity is what it is. A few lines, not an essay.
3. **T / S complexity for the crucial functions** (a small table is fine).
   Rough upper bounds explainable in one sentence; graphs in O(V+E), grids in
   O(R*C).
4. **The full runnable code**, syntax-highlighted.

### The file

One runnable file, same skeleton every time:
problem comment -> includes -> using -> free helpers / solution -> test
function -> main.

### Header block

```cpp
#include <iostream>
#include <vector>
#include <string>
using std::cout;
using std::string;
using std::vector;
```

- **Include only the headers you use.**
- **`using std::X;` for everything you use** — types, `cout`, and functions
  (`using std::max;`, `using std::sort;`, `using std::priority_queue;`).
  **Never write `std::` in the body**; never mix the two styles.
- Never `#include <bits/stdc++.h>` (missing on macOS clang). Never
  `using namespace std`.
- No macros or shorthand typedefs (`#define ll`, `vi`, `pii`).

### Functions and classes

- **Free functions** for algorithm problems; a **class only for design
  problems** (LRU, hit counter, KV store). Never `class Solution`.
- In a class, **data members first**, then private helpers, then `public:`.
- **Multi-part problems: one section per part, in part order.** Each section
  is: a divider line, a 1–2 line recap of that part's question, its helpers,
  then its core solution. A helper shared by several parts sits in the first
  part that uses it. Test code gets its own section at the end.

  ```cpp
  // ==================== (1) ====================
  // keep the strs with the min proportion, drop the chars other strs have, concat

  double proportion(const string& s) { ... }
  string lowestProportion(const vector<string>& words) { ... }

  // ==================== (2) ====================
  // among those strs keep the ones whose min sim to the others is lowest
  ...
  // ==================== tests ====================
  ```
- A given signature is kept exactly. Your own signature: read-only
  containers by `const&`, scalars by value, return by value.
- **No lambdas except a `sort` comparator.** Any other helper (including
  recursion) is a separate free function with explicit parameters, passing
  the containers it reads by `const&`. No `std::function`.
- A struct only for a domain record the problem talks about, or reusable
  machinery (DSU, list node). No templates or wrapper structs otherwise.
- Hand-written linked structures when a design needs one (LRU/LFU: own node
  with prev/next, embedded `Node head{}, tail{}` sentinels, destructor, and
  the two deleted copy operations).

### Statements that are fastest to write correctly

- **Sizes:** `int n = nums.size();` once at the top. `(int)v.size()` only
  where the size changes inside the loop. Never `i < v.size() - 1`.
- **Loops:** range-for with `const auto&` / `auto&`; an index loop only when
  the index matters.
- **Braces on every if/for/while body.** One-line form is fine:
  `if (seen[v]) { continue; }`.
- **Early `return` / `continue`** instead of flag variables.
- **Bounded keys** (26 letters, 128 ASCII, values up to ~1e5):
  `vector<int> cnt(26, 0);`. Otherwise `unordered_map`. Read with `find` /
  `count`; `operator[]` default-inserts.
- **BFS:** `queue` with `front`, `pop`, `push`. **Stack:** a `vector` with
  `push_back`, `back`, `pop_back`.
- **Heaps:** `priority_queue<int>` is a max-heap. Min-heap:
  `priority_queue<int, vector<int>, greater<int>>`. Multi-key: store a
  `pair`/`tuple` and negate a field instead of writing a comparator.
- **Sorting:** default `sort` when the natural order works; otherwise an
  inline lambda comparator with strict `<` only (the one allowed lambda).
- **Integer width:** `long long` once sums or products can pass ~2e9. Widen
  before the op: `1LL * a * b`. Shifts: `1u << i` / `1LL << i`. Sentinels
  from `<climits>`: `INT_MAX`, `LLONG_MAX`.
- **Chars:** `c >= '0' && c <= '9'` (not `isdigit`, UB on a negative
  `char`); `c - 'a'` only under a lowercase constraint.
- **String parsing:** a plain character loop. **No `<sstream>`,
  stringstream, or getline.**
- **Structured bindings** work on `pair`, `tuple`, structs, map entries —
  never on `vector` (`int u = e[0], v = e[1];`).
- `auto [a, b] = stk.back();` copies; do that before `pop_back`.
  `auto& [a, b]` would dangle after the pop.
- **Graphs:** adjacency list named `graph` (or `children` / `parents`) with a
  comment saying what an edge means; traversal variables `cur` / `nxt`.
- **Random:** `rand() % k` (`using std::rand;`), seeded once if needed.
- **Recursion deeper than ~1e4** -> explicit stack.
- **Line length <= 90 columns.** A trailing comment that doesn't fit moves to
  its own line above the code.
- **Leave out** unless asked: `reserve`, `max_load_factor`, `noexcept`,
  `const` member functions, smart pointers, error handling beyond the spec.

### Comments: four kinds only

1. Top of file: 1–3 line problem statement. Follow-ups go in the closing
   `// follow-up:` block (see Follow-ups).
2. Above each function: technique, `T:`, `S:` — a rough upper bound
   explainable in one sentence.
3. Every important data-structure declaration: what it stores, not how it
   works (`// course -> courses that require it`).
4. A few decision comments where an order or guard is load-bearing.

Nothing else. **No comments on test lines.** The reasoning is said out loud.

**Comment wording:** write short words in full (`with`, `without`; never `w/`,
`w/o`), and abbreviate long common words: `num`, `str`, `init`, `idx`, `len`,
`prev`, `cur`, `max`, `min`. Problem titles keep their official wording.

### Follow-ups

Every follow-up, in the file and in chat, is a numbered one-liner
`N. <variant> -> <what changes>`: name the data structure, formula or index
expression that changes, in the fewest words.

```cpp
// follow-up:
// 1. letter for a given '_' -> one more dimension: posCnt[i][word[i] - 'a']++
// 2. board after guessing c -> hash map pattern ("_pp__") -> num of fitting words
// 3. min worst-case candidates -> minimax: per letter, pattern -> count; min of max group
```

- One line each, <= 90 columns including the `// N. ` prefix; no continuation
  lines, no "because ..." paragraphs. An idea that needs more is its own
  solution, written only when asked.
- In chat, list follow-ups the same way: a numbered list of one-liners, then
  code only for the one the person asks about.
- The block sits at the end of the file, after `main`.

### Tests

- **One `test` function** that takes a short label, the inputs, and `want`,
  and prints only `label PASS` or `label FAIL`:
  `cout << label << (f(x) == want ? " PASS\n" : " FAIL\n");`
  No "got X expected Y", no `assert`, no summary line. Use `want`, not
  `expected`.
- **Design problems:** `void check(bool ok, const string& label)` printing
  `label PASS/FAIL`, and a short call sequence in `main`.
- **2–4 cases**, each chosen for maximum coverage, in the **simplest
  canonical shape with domain-meaningful values** (diamond `0->1->3,
  0->2->3`; permissions `"r"/"w"/"x"`; the given examples; empty; the
  adversarial case for the mechanism). No convoluted data.
- **Several valid answers:** compare a canonical (sorted) form or a validity
  check.
- **Doubles:** `fabs(got - want) < 1e-9`.
- **Trees and lists:** nodes on the stack (`TreeNode a(5), b(1); a.left =
  &b;` or a `vector<ListNode>` linked afterwards). Free anything the
  algorithm allocates.
- **Follow-ups get no tests.**

```cpp
// Algorithm problem
void test(const string& label, int n, const vector<vector<int>>& prereqs, bool want) {
    cout << label << (canFinish(n, prereqs) == want ? " PASS\n" : " FAIL\n");
}

// Design problem
void check(bool ok, const string& label) {
    cout << label << (ok ? " PASS\n" : " FAIL\n");
}
```

### Writing order in the interview

1. Header and using block.
2. Signature returning a placeholder value.
3. `test` and `main` with the given examples. **Compile now**: signature
   typos surface while nothing else can be wrong.
4. Implement.
5. Run. Fix one failure at a time and rerun between fixes.
6. Add the edge case that targets the code you trust least.

Local practice:

```bash
g++ -std=c++17 -Wall -Wextra -g -fsanitize=address,undefined file.cpp -o file && ./file
```

On GCC, add `-D_GLIBCXX_DEBUG` to bounds-check `v[i]`.

### Complete example

```cpp
// LC 207 Course Schedule: n courses, prereq [a, b] = take b before a. Can all finish?
#include <iostream>
#include <vector>
#include <string>
#include <queue>
using std::cout;
using std::string;
using std::vector;
using std::queue;

// Kahn's BFS on indegrees; leftover courses sit on a cycle. T: O(V+E), S: O(V+E).
bool canFinish(int n, const vector<vector<int>>& prereqs) {
    vector<vector<int>> graph(n);   // graph[b] = courses unlocked by b
    vector<int> indeg(n, 0);        // indeg[a] = prereqs of a not yet taken
    for (const auto& p : prereqs) {
        graph[p[1]].push_back(p[0]);
        indeg[p[0]]++;
    }
    queue<int> q;                   // courses with every prereq taken
    for (int c = 0; c < n; c++) {
        if (indeg[c] == 0) { q.push(c); }
    }
    int taken = 0;
    while (!q.empty()) {
        int cur = q.front();
        q.pop();
        taken++;
        for (int nxt : graph[cur]) {
            if (--indeg[nxt] == 0) { q.push(nxt); }
        }
    }
    return taken == n;
}

void test(const string& label, int n, const vector<vector<int>>& prereqs, bool want) {
    cout << label << (canFinish(n, prereqs) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("diamond", 4, {{1, 0}, {2, 0}, {3, 1}, {3, 2}}, true);
    test("cycle", 2, {{1, 0}, {0, 1}}, false);
    test("no prereqs", 1, {}, true);
}
```
