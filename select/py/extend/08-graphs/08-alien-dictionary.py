# LC 269 Alien Dictionary (Hard) — build edges + Kahn's topological sort
# words are sorted by an unknown alien alphabet; return any valid order of the letters
# that appear, or "" if none is consistent
#
# clarify:
# letters -> lowercase a-z
# a word before its own prefix ("abc", "ab") -> invalid, ""
# cycle between letters -> ""
# several valid orders -> any one

import heapq
from collections import deque


# core idea: the first differing letter of each adjacent pair gives an edge; Kahn's BFS
# T: O(C + V + E), S: O(V + E), C = total characters, V <= 26
def alien_order(words):
    # graph[c] = letters that must come after c (a set dedupes edges)
    graph = []
    for _ in range(26):
        graph.append(set())
    # indeg[c] = distinct letters that must come before c
    indeg = [0] * 26
    # present[c] = c appears in some word
    present = [False] * 26
    for word in words:
        for c in word:
            present[ord(c) - ord("a")] = True

    for i in range(len(words) - 1):
        first = words[i]
        second = words[i + 1]
        length = min(len(first), len(second))
        pos = 0
        while pos < length and first[pos] == second[pos]:
            pos += 1
        if pos == length:
            # second is a proper prefix of first yet comes after it: impossible
            if len(first) > len(second):
                return ""
            continue
        before = ord(first[pos]) - ord("a")
        after = ord(second[pos]) - ord("a")
        # count each edge once, or indeg[after] never reaches 0
        if after in graph[before]:
            continue
        graph[before].add(after)
        indeg[after] += 1

    # present letters with no unplaced predecessor
    q = deque()
    letter_cnt = 0
    for c in range(26):
        if not present[c]:
            continue
        letter_cnt += 1
        if indeg[c] == 0:
            q.append(c)
    order = []
    while q:
        cur = q.popleft()
        order.append(chr(ord("a") + cur))
        for nxt in graph[cur]:
            indeg[nxt] -= 1
            if indeg[nxt] == 0:
                q.append(nxt)
    # letters left out sit on a cycle
    if len(order) != letter_cnt:
        return ""
    return "".join(order)


# the letter graph: c -> set of later letters; None on a bad prefix
def letter_graph(words):
    graph = {}
    for word in words:
        for c in word:
            if c not in graph:
                graph[c] = set()
    for i in range(len(words) - 1):
        first = words[i]
        second = words[i + 1]
        length = min(len(first), len(second))
        pos = 0
        while pos < length and first[pos] == second[pos]:
            pos += 1
        if pos < length:
            graph[first[pos]].add(second[pos])
        elif len(first) > len(second):
            return None
    return graph


def indegrees(graph):
    indeg = {}
    for c in graph:
        indeg[c] = 0
    for c in graph:
        for nxt in graph[c]:
            indeg[nxt] += 1
    return indeg


# ==================== follow-up 1 ====================
# lexicographically smallest order -> min-heap instead of the queue, O(C + 26 log 26)

# T: O(C + 26 log 26), S: O(V + E)
def alien_order_smallest(words):
    graph = letter_graph(words)
    if graph is None:
        return ""
    indeg = indegrees(graph)
    heap = []
    for c in graph:
        if indeg[c] == 0:
            heapq.heappush(heap, c)
    order = []
    while heap:
        cur = heapq.heappop(heap)
        order.append(cur)
        for nxt in graph[cur]:
            indeg[nxt] -= 1
            if indeg[nxt] == 0:
                heapq.heappush(heap, nxt)
    if len(order) != len(graph):
        return ""
    return "".join(order)


# ==================== follow-up 2 ====================
# is the order unique? -> queue size > 1 at any pop means not unique

# False also when there is no valid order. T: O(C + V + E), S: O(V + E)
def is_order_unique(words):
    graph = letter_graph(words)
    if graph is None:
        return False
    indeg = indegrees(graph)
    q = deque()
    for c in graph:
        if indeg[c] == 0:
            q.append(c)
    placed = 0
    while q:
        if len(q) > 1:
            return False
        cur = q.popleft()
        placed += 1
        for nxt in graph[cur]:
            indeg[nxt] -= 1
            if indeg[nxt] == 0:
                q.append(nxt)
    return placed == len(graph)


# ==================== follow-up 3 ====================
# verify a given order (LC 953) -> letter -> rank, compare each adjacent pair

# T: O(C), S: O(26)
def is_alien_sorted(words, order):
    rank = {}
    for i in range(len(order)):
        rank[order[i]] = i
    for i in range(len(words) - 1):
        first = words[i]
        second = words[i + 1]
        length = min(len(first), len(second))
        pos = 0
        while pos < length and first[pos] == second[pos]:
            pos += 1
        if pos == length:
            if len(first) > len(second):
                return False
        elif rank[first[pos]] > rank[second[pos]]:
            return False
    return True


# ==================== tests ====================


def test(label, words, want):
    ok = alien_order(words) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("chain", ["ba", "bc", "ac", "cab"], "bac")
    test("dup-edge", ["aa", "ab", "ba"], "ab")
    test("cycle", ["a", "b", "a"], "")
    test("bad-prefix", ["abc", "ab"], "")


main()

# follow-up:
# 1. lexicographically smallest order -> min-heap instead of the queue, O(C + 26 log 26)
# 2. is the order unique? -> queue size > 1 at any pop means not unique
# 3. verify a given order (LC 953) -> letter -> rank, compare each adjacent pair
