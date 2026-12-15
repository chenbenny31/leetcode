"""
for each day, num of days until a warmer temp, 0 if none

clarify:
    equal temps -> not warmer
    no more warmer day -> 0
"""

# stack of idxs still waiting for warmer day, temps decre toward top
# meet with warmer, keep comp top and write out
def daily_temperatures(temps):
    out = [0] * len(temps)
    stk = []  # idx with decre temps, waiting for warmer temp
    for i in range(len(temps)):
        while stk and temps[stk[-1]] < temps[i]:
            last = stk.pop()
            out[last] = i - last
        stk.append(i)
    return out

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


# circular-arr -> loop i over 2n, idx i%n
# next greater val, wraps around, -1 if none
def next_greater_circular(nums):
    n = len(nums)
    out = [-1] * n
    stk = []
    for i in range(2 * n):
        cur_val = nums[i % n]
        while stk and nums[stk.top()] < cur_val:
            out[stk.pop()] = cur_val
        if i < n:  # only append valid i
            stk.append(i)
    return out

# stock span -> stack of (price, span)
# span = consec days up to today with price <= today's
class StockSpanner:
    def __init__(self):
        self.stk = []  # [(price, span),] price strictly decre toward top

    def next(self, price):
        span = 1
        while self.stk and self.stk[-1][0] <= price:
            span += self.stk.pop()[1]
        self.stk.append((price, span))
        return span

