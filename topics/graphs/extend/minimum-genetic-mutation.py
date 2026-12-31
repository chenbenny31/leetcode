# problem:
# LC 433 Minimum Genetic Mutation
# Return minimum one-letter mutations from start to end using allowed genes

# clarify:
# unreachable -> -1

# design:
# BFS through unused bank entries one substitution away


from collections import deque


# T: O(n*L^2), S: O(n*L)
def min_mutation(start, end, bank):
    unused = set(bank)
    unused.discard(start)
    queue = deque([(start, 0)])
    while queue:
        gene, steps = queue.popleft()
        if gene == end:
            return steps
        for i in range(len(gene)):
            for ch in "ACGT":
                nxt = gene[:i] + ch + gene[i + 1:]
                if nxt in unused:
                    unused.remove(nxt)
                    queue.append((nxt, steps + 1))
    return -1


def test(label, start, end, bank, want):
    ok = min_mutation(start, end, bank) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("mutation", 'AACCGGTT', 'AACCGGTA', ['AACCGGTA'], 1)
    test("missing", 'AACCGGTT', 'AACCGGTA', [], -1)


main()


# follow-up:
# 1. large bank -> expand the smaller frontier from both ends
# 2. related problem -> graphs/must/word-ladder.py
