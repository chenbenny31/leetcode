# problem:
# LC 277 Find the Celebrity (Medium)
# find the person known by everyone else who knows no one, or -1, with as few
# knows(a, b) calls as possible

# clarify:
# n = 1 -> 0, nobody to ask about
# no celebrity -> -1, the second pass rejects the candidate
# knows(i, i) -> never asked
# call budget -> at most 3(n - 1) calls, results are not cached

# design:
# elimination, then verify
# each knows(cand, i) rules out one of the two; verify the single survivor


# T: O(n) knows calls, S: O(1)
def find_celebrity(n, knows):
    if not n:
        return -1
    candidate = 0
    for i in range(1, n):
        if knows(candidate, i):
            candidate = i
    for i in range(n):
        if i != candidate and (knows(candidate, i) or not knows(i, candidate)):
            return -1
    return candidate


def test(label, matrix, want):
    got = find_celebrity(len(matrix), lambda a, b: matrix[a][b])
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("celebrity-last", [[1, 1, 1], [1, 1, 1], [0, 0, 1]], 2)
    test("mutual-friends", [[1, 1], [1, 1]], -1)
    test("unknown-by-one", [[1, 1, 1], [0, 1, 0], [0, 0, 1]], -1)
    test("alone", [[1]], 0)
    test("empty", [], -1)


main()


# follow-up:
# 1. expensive queries -> cache previous knows results
# 2. fewer calls -> reuse comparisons won by the final candidate
