# LC 739 Daily Temperatures (Medium) — monotonic decreasing stack
# for each day, the num of days until a warmer temperature; 0 if there is none
#
# clarify:
# equal temperature -> not warmer
# no warmer day later -> 0


# core idea: a stack of idxs still waiting for a warmer day (temps decrease toward the
# top); a warmer day pops and answers every colder day on top
# T: O(n), S: O(n)
def daily_temperatures(temps):
    answer = [0] * len(temps)
    # idxs of days without a warmer day yet
    waiting = []
    for i in range(len(temps)):
        while waiting and temps[waiting[-1]] < temps[i]:
            j = waiting.pop()
            answer[j] = i - j
        waiting.append(i)
    return answer


# ==================== follow-up 2 ====================
# circular array (LC 503) -> loop i over 2n, idx i % n

# LC 503: next greater value, the array wraps around; -1 if none. T: O(n), S: O(n)
def next_greater_circular(nums):
    n = len(nums)
    answer = [-1] * n
    waiting = []
    # the second lap only answers idxs still waiting; it pushes nothing new
    for i in range(2 * n):
        x = nums[i % n]
        while waiting and nums[waiting[-1]] < x:
            answer[waiting.pop()] = x
        if i < n:
            waiting.append(i)
    return answer


# ==================== follow-up 3 ====================
# stock span (LC 901) -> stack of (price, span), pop while <= price

# LC 901: span = num of consecutive days up to today with a price <= today's
# T: amortized O(1) per call, S: O(n)
class StockSpanner:
    def __init__(self):
        # (price, span); prices strictly decrease toward the top
        self.stack = []

    def next(self, price):
        span = 1
        # a day with a smaller or equal price is inside today's span from now on
        while self.stack and self.stack[-1][0] <= price:
            span += self.stack.pop()[1]
        self.stack.append((price, span))
        return span


# ==================== tests ====================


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

# follow-up:
# 1. next greater value (LC 496) -> same stack, store temps[i] instead of i - j
# 2. circular array (LC 503) -> loop i over 2n, idx i % n
# 3. stock span (LC 901) -> stack of (price, span), pop while <= price
# 4. previous / next smaller -> flip the comparison; the stack rises toward the top
# 5. car fleet (LC 853) -> sort by position desc, stack of arrival times
