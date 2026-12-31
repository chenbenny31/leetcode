# problem:
# LC 444 Sequence Reconstruction
# Is nums the unique shortest common supersequence of the given subsequences

# clarify:
# input -> nums is a permutation, each value must appear

# design:
# Kahn BFS must have exactly one choice matching each expected value


from collections import Counter, defaultdict, deque


# T: O(V+E), S: O(V+E)
def sequence_reconstruction(nums, sequences):
    graph = defaultdict(set)
    indegree = Counter()
    seen = set()
    for seq in sequences:
        seen.update(seq)
        for i in range(1, len(seq)):
            a = seq[i - 1]
            b = seq[i]
            if b not in graph[a]:
                graph[a].add(b)
                indegree[b] += 1
    if seen != set(nums):
        return False
    ready = deque([x for x in nums if not indegree[x]])
    for x in nums:
        if len(ready) != 1 or ready.popleft() != x:
            return False
        for nxt in graph[x]:
            indegree[nxt] -= 1
            if not indegree[nxt]:
                ready.append(nxt)
    return True


def test(label, nums, sequences, want):
    ok = sequence_reconstruction(nums, sequences) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("unique", [1, 2], [[1, 2]], True)
    test("ambiguous", [1, 2], [[1], [2]], False)
    test("missing", [1, 2], [[1]], False)


main()


# follow-up:
# 1. find ambiguity -> report the first pair available at once
# 2. related problem -> graphs/must/course-schedule.py
