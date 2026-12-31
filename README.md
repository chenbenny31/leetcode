# LeetCode in Python

500 standalone Python files across [19 topics](#topic-index). The collection includes 496 problems with LeetCode IDs and four interview drills. All solutions use the Python standard library.

## Quick start

From the repository root, run [Two Sum](topics/arrays-hashing/must/two-sum.py) and its examples with Python 3.

```sh
python3 -B topics/arrays-hashing/must/two-sum.py
```

Most examples print a label and `PASS` or `FAIL`. Linked-list examples can show actual and expected values side by side with `?=`. Each file calls `main()` when loaded, so importing it also runs its examples.

To find a problem by LeetCode ID, search the title line. For example, to find LC 146, run

```sh
grep -l '^# LC 146 ' topics/*/*/*.py
```

## How to practice

Start with the 150 problems in `must/`. Each introduces a pattern you can reuse. Use the 350 problems in `extend/` to practice variations and less common cases. The topic index links directly to each set.

For example, practice [Reverse Linked List](topics/linked-list/must/reverse-list.py) before [Reverse Nodes in k-Group](topics/linked-list/extend/reverse-k-group.py). The second problem adds group boundaries and a partial final group.

1. Read the problem and `clarify` notes. Pick a small input that exposes an edge case.
2. Write your solution, then compare the `design` and time and space bounds (`T` and `S`).
3. Run the examples in `main()`. Try a follow-up by changing one constraint and explaining how it affects the algorithm.

For example, [Two Sum](topics/arrays-hashing/must/two-sum.py) uses a hash map to find a complement. With sorted input, [Two Sum II](topics/two-pointers/extend/two-sum-ii.py) uses two pointers and constant extra space. Watch the output convention, too. The first problem uses zero-based indices and the second uses one-based indices.

Follow-ups appear after `main()`. A `# standalone:` path starts at [topics/](topics/) and points to a separate solution with its own examples.

## Topic index

| Topic | Must | Extend | Representative problem | Technique |
|---|---:|---:|---|---|
| [arrays-hashing](topics/arrays-hashing/) | [8](topics/arrays-hashing/must/) | [26](topics/arrays-hashing/extend/) | [Two Sum](topics/arrays-hashing/must/two-sum.py) | Complement lookup |
| [two-pointers](topics/two-pointers/) | [10](topics/two-pointers/must/) | [12](topics/two-pointers/extend/) | [Container With Most Water](topics/two-pointers/must/container-most-water.py) | Eliminate the shorter side |
| [sliding-window](topics/sliding-window/) | [6](topics/sliding-window/must/) | [11](topics/sliding-window/extend/) | [Longest Substring Without Repeating Characters](topics/sliding-window/must/longest-substring-no-repeat.py) | Maintain a duplicate-free window |
| [binary-search](topics/binary-search/) | [7](topics/binary-search/must/) | [18](topics/binary-search/extend/) | [Capacity to Ship Packages Within D Days](topics/binary-search/extend/capacity-to-ship-packages-within-d-days.py) | Binary search on the answer |
| [stack](topics/stack/) | [9](topics/stack/must/) | [18](topics/stack/extend/) | [Valid Parentheses](topics/stack/must/valid-parentheses.py) | Match nested delimiters |
| [monotonic-sweep](topics/monotonic-sweep/) | [1](topics/monotonic-sweep/must/) | [5](topics/monotonic-sweep/extend/) | [Shortest Subarray with Sum at Least K](topics/monotonic-sweep/must/shortest-subarray-sum-k.py) | Prefix sums and a monotonic deque |
| [linked-list](topics/linked-list/) | [6](topics/linked-list/must/) | [16](topics/linked-list/extend/) | [Reverse Linked List](topics/linked-list/must/reverse-list.py) | Rewire pointers in place |
| [trees](topics/trees/) | [11](topics/trees/must/) | [42](topics/trees/extend/) | [Binary Tree Level Order Traversal](topics/trees/must/level-order.py) | Breadth-first search by level |
| [trie](topics/trie/) | [3](topics/trie/must/) | [1](topics/trie/extend/) | [Word Search II](topics/trie/must/word-search-ii.py) | Prefix pruning during DFS |
| [heap](topics/heap/) | [10](topics/heap/must/) | [14](topics/heap/extend/) | [Kth Largest Element in an Array](topics/heap/must/kth-largest.py) | Bounded min-heap |
| [intervals-greedy](topics/intervals-greedy/) | [10](topics/intervals-greedy/must/) | [17](topics/intervals-greedy/extend/) | [Merge Intervals](topics/intervals-greedy/must/merge-intervals.py) | Sort and merge overlapping ranges |
| [graphs](topics/graphs/) | [10](topics/graphs/must/) | [37](topics/graphs/extend/) | [Number of Islands](topics/graphs/must/number-of-islands.py) | Flood fill |
| [advanced-graphs](topics/advanced-graphs/) | [7](topics/advanced-graphs/must/) | [14](topics/advanced-graphs/extend/) | [Network Delay Time](topics/advanced-graphs/must/network-delay.py) | Dijkstra’s algorithm |
| [backtracking](topics/backtracking/) | [9](topics/backtracking/must/) | [12](topics/backtracking/extend/) | [Combination Sum](topics/backtracking/must/combination-sum.py) | Explore choices with a remaining target |
| [dp](topics/dp/) | [17](topics/dp/must/) | [45](topics/dp/extend/) | [Coin Change](topics/dp/must/coin-change.py) | Minimum cost per amount |
| [bit-math-matrix](topics/bit-math-matrix/) | [12](topics/bit-math-matrix/must/) | [25](topics/bit-math-matrix/extend/) | [Counting Bits](topics/bit-math-matrix/must/counting-bits.py) | Reuse smaller bit counts |
| [parser](topics/parser/) | [1](topics/parser/must/) | [7](topics/parser/extend/) | [Number of Atoms](topics/parser/must/number-of-atoms.py) | Stack of frequency maps |
| [string-matching](topics/string-matching/) | [1](topics/string-matching/must/) | [4](topics/string-matching/extend/) | [Longest Duplicate Substring](topics/string-matching/must/longest-duplicate-substring.py) | Binary search and rolling hash |
| [design](topics/design/) | [12](topics/design/must/) | [26](topics/design/extend/) | [LRU Cache](topics/design/must/lru-cache.py) | Hash map and doubly linked list |

## Adding a problem

Choose `topics/<topic>/must/` for a core pattern or `topics/<topic>/extend/` for a variant. Keep the LeetCode ID in the title comment and use an unnumbered filename. Start each file with three comment blocks.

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

For stateful problems, call the methods in `main()` and compare results with `test(label, got, want)`. For linked-list outputs, build the input in `main()` and use [`print_list(head, want)`](topics/linked-list/must/reverse-list.py) as the only helper.

Cover the normal path, meaningful boundaries and special cases without a fixed test count. Keep follow-ups after the `main()` call.

When a variant deserves its own file, link it from the original problem with a comment such as `# standalone: two-pointers/extend/two-sum-ii.py`.

## License

[GNU General Public License v3.0](LICENSE)
