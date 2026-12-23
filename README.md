# LeetCode in Python

500 standalone Python files across [19 topics](#topic-index). The collection includes 496 problems with LeetCode IDs and four interview drills. All solutions use the Python standard library.

## Quick start

From the repository root, run [Two Sum](topics/arrays-hashing/two-sum.py) and its examples with Python 3.

```sh
python3 -B topics/arrays-hashing/two-sum.py
```

Most examples print a label and `PASS` or `FAIL`. Linked-list examples can show actual and expected values side by side with `?=`. Each file calls `main()` when loaded, so importing it also runs its examples.

To find a problem by LeetCode ID, search the title line. For example, to find LC 146, run

```sh
grep -l '^# LC 146 ' topics/*/*.py
```

## How to practice

1. Read the problem and `clarify` notes. Pick a small input that exposes an edge case.
2. Write your solution, then compare the `design` and time and space bounds (`T` and `S`).
3. Run the examples in `main()`. Try a follow-up by changing one constraint and explaining how it affects the algorithm.

For example, [Two Sum](topics/arrays-hashing/two-sum.py) uses a hash map to find a complement. With sorted input, [Two Sum II](topics/two-pointers/two-sum-ii.py) uses two pointers and constant extra space. Watch the output convention, too. The first problem uses zero-based indices and the second uses one-based indices.

Follow-ups appear after `main()`. A `# standalone:` path starts at [topics/](topics/) and points to a separate solution with its own examples.

## Topic index

| Topic | Files | Representative problem | Technique |
|---|---:|---|---|
| [arrays-hashing](topics/arrays-hashing/) | 34 | [Two Sum](topics/arrays-hashing/two-sum.py) | Complement lookup |
| [two-pointers](topics/two-pointers/) | 22 | [Container With Most Water](topics/two-pointers/container-most-water.py) | Eliminate the shorter side |
| [sliding-window](topics/sliding-window/) | 17 | [Longest Substring Without Repeating Characters](topics/sliding-window/longest-substring-no-repeat.py) | Maintain a duplicate-free window |
| [binary-search](topics/binary-search/) | 25 | [Capacity to Ship Packages Within D Days](topics/binary-search/capacity-to-ship-packages-within-d-days.py) | Binary search on the answer |
| [stack](topics/stack/) | 27 | [Valid Parentheses](topics/stack/valid-parentheses.py) | Match nested delimiters |
| [monotonic-sweep](topics/monotonic-sweep/) | 6 | [Shortest Subarray with Sum at Least K](topics/monotonic-sweep/shortest-subarray-sum-k.py) | Prefix sums and a monotonic deque |
| [linked-list](topics/linked-list/) | 22 | [Reverse Linked List](topics/linked-list/reverse-list.py) | Rewire pointers in place |
| [trees](topics/trees/) | 53 | [Binary Tree Level Order Traversal](topics/trees/level-order.py) | Breadth-first search by level |
| [trie](topics/trie/) | 4 | [Word Search II](topics/trie/word-search-ii.py) | Prefix pruning during DFS |
| [heap](topics/heap/) | 24 | [Kth Largest Element in an Array](topics/heap/kth-largest.py) | Bounded min-heap |
| [intervals-greedy](topics/intervals-greedy/) | 27 | [Merge Intervals](topics/intervals-greedy/merge-intervals.py) | Sort and merge overlapping ranges |
| [graphs](topics/graphs/) | 47 | [Number of Islands](topics/graphs/number-of-islands.py) | Flood fill |
| [advanced-graphs](topics/advanced-graphs/) | 21 | [Network Delay Time](topics/advanced-graphs/network-delay.py) | Dijkstra’s algorithm |
| [backtracking](topics/backtracking/) | 21 | [Combination Sum](topics/backtracking/combination-sum.py) | Explore choices with a remaining target |
| [dp](topics/dp/) | 62 | [Coin Change](topics/dp/coin-change.py) | Minimum cost per amount |
| [bit-math-matrix](topics/bit-math-matrix/) | 37 | [Counting Bits](topics/bit-math-matrix/counting-bits.py) | Reuse smaller bit counts |
| [parser](topics/parser/) | 8 | [Number of Atoms](topics/parser/number-of-atoms.py) | Stack of frequency maps |
| [string-matching](topics/string-matching/) | 5 | [Longest Duplicate Substring](topics/string-matching/longest-duplicate-substring.py) | Binary search and rolling hash |
| [design](topics/design/) | 38 | [LRU Cache](topics/design/lru-cache.py) | Hash map and doubly linked list |

## Adding a problem

Use `topics/<topic>/<problem-slug>.py`. Keep the LeetCode ID in the title comment and use an unnumbered filename. Start each file with three comment blocks.

- `# problem:` — title, inputs, output and rules
- `# clarify:` — assumptions and edge cases
- `# design:` — the key data structure, invariant or algorithm

Put `# T: O(...), S: O(...)` immediately above each solution function or class. For multiple solutions, give each its own bounds.

Keep examples in `main()` without a test banner. Use at most one test helper per file. Prefer `test(label, ..., want)` for ordinary inputs.

```python
def test(label, n, want):
    ok = is_happy(n) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("happy", 19, True)
    test("cycle", 2, False)


main()
```

For stateful problems, call the methods in `main()` and compare results with `test(label, got, want)`. For linked-list outputs, build the input in `main()` and use [`print_list(head, want)`](topics/linked-list/reverse-list.py) as the only helper.

Cover the normal path, meaningful boundaries and special cases without a fixed test count. Keep follow-ups after the `main()` call.

When a variant deserves its own file, link it from the original problem with a `# standalone:` comment.

## License

[GNU General Public License v3.0](LICENSE)
