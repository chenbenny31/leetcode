# problem:
# LC 502 IPO (Hard)
# starting with capital w, finish at most k projects (project i needs capital[i] and
# adds profits[i]); return the maximum capital

# clarify:
# nothing affordable -> stop early with the cur w
# k = 0 -> return w
# each project -> done at most once
# profits -> assumed >= 0; the final capital is assumed to fit in int

# design:
# sort by capital + max-heap of profits
# each round unlock affordable projects into a max-heap and take the best


from heapq import heappop, heappush


# T: O((n + k) log n), S: O(n)
def find_maximized_capital(k, capital, profits, required):
    projects = sorted(zip(required, profits))
    heap = []
    i = 0
    for _ in range(k):
        while i < len(projects) and projects[i][0] <= capital:
            heappush(heap, -projects[i][1])
            i += 1
        if not heap:
            break
        capital -= heappop(heap)
    return capital


def test(label, k, capital, profits, required, want):
    got = find_maximized_capital(k, capital, profits, required)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("unlock-chain", 2, 0, [1, 5, 3], [0, 1, 2], 6)
    test("k-limits", 1, 0, [2, 9], [0, 0], 9)
    test("unaffordable", 3, 1, [4, 4], [5, 6], 1)
    test("zero-k", 0, 3, [4], [0], 3)


main()


# follow-up:
# 1. negative profits -> stop when best gain is nonpositive
# 2. trace projects -> include their indices in the heap
