"""
for each day, the num of days until a warmer temp, 0 if none

clarify:
    equal temp -> not warmer
"""

# stack of idxs still waiting for warmer day, with their temps decre
# on a warmer day, pops stack and answer for colder days on top
# T: O(n), S: O(n)
def daily_temperatures(temps):
    result = [0] * len(temps)
    waiting = []  # idxs of days without warmer day yet
    for i in range(len(temps)):
        while waiting and temps[waiting[-1]] < temps[i]:
            j = waiting.pop()
            result[j] = i - j
        waiting.append(i)
    return result

def test(label, temps, want):
    ok = daily_temperatures(temps) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("empty", [], [])
    test("one", [5], [0])
    test("rising", [1, 2, 3], [1, 1, 0])
    test("falling", [3, 2, 1], [0, 0, 0])
    test("equal-not-warmer", [2, 2], [0, 0])
    test("one-day-pops-many", [3, 1, 2, 4], [3, 1, 1, 0])


main()

# next greater value -> same stack, store val instead of idx diff
# circular array -> loop i over 2n, idx = i % n
# stock span -> stack of (price, span), pop while <= price
