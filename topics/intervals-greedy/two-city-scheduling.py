# problem:
# LC 1029 Two City Scheduling (Medium)
# costs[i] = {aCost, bCost}; send exactly half the people to each city and return the
# minimum total cost

# clarify:
# people count -> even (LC), n / 2 per city
# tie in aCost - bCost -> either order gives the same total
# empty costs -> 0
# input -> the caller's order is unchanged

# design:
# sort by cost difference
# sort by aCost - bCost; the first half goes to A, the rest to B


# T: O(n log n), S: O(n) for the copy
def two_city_sched_cost(costs):
    order = sorted(costs, key=lambda x: x[0] - x[1])
    total = 0
    for i, pair in enumerate(order):
        if i < len(order) // 2:
            total += pair[0]
        else:
            total += pair[1]
    return total


def test(label, costs, want):
    got = two_city_sched_cost(costs)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("swap", [[1, 5], [5, 1]], 2)
    test("ties", [[10, 10], [10, 10]], 20)
    test("four", [[5, 1], [4, 2], [1, 9], [2, 8]], 6)
    test("empty", [], 0)


main()


# follow-up:
# 1. unequal quotas -> split at city A capacity
# 2. many cities -> min-cost flow with capacity edges
