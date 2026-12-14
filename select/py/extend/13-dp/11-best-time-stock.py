# LC 121 Best Time to Buy and Sell Stock (Easy) — running min, one pass
# prices[i] = price on day i; buy once, sell on a later day; return max profit, 0 if none
#
# clarify:
# prices non-empty -> prices[0] is safe
# sell strictly after buy -> same day = profit 0
# at most one transaction -> more: follow-up (LC 122 / 188)
# profit fits in int -> yes


# core idea: sell today against the cheapest earlier day; keep the best profit
# T: O(n), S: O(1)
def max_profit(prices):
    # cheapest price seen so far
    min_price = prices[0]
    best = 0
    for price in prices:
        best = max(best, price - min_price)
        min_price = min(min_price, price)
    return best


# ==================== follow-up 1 ====================
# unlimited transactions (LC 122) -> add every positive day-to-day rise


# T: O(n), S: O(1)
def max_profit_unlimited(prices):
    total = 0
    for i in range(1, len(prices)):
        if prices[i] > prices[i - 1]:
            total += prices[i] - prices[i - 1]
    return total


# ==================== follow-up 2 ====================
# strictly larger later, -1 if none (LC 2016) -> same scan; start best at -1


# T: O(n), S: O(1)
def maximum_difference(nums):
    smallest = nums[0]
    best = -1
    for num in nums:
        if num > smallest:
            best = max(best, num - smallest)
        smallest = min(smallest, num)
    return best


# ==================== follow-up 4 ====================
# max alternating subsequence sum (LC 1911) -> two states even / odd; answer = odd


# T: O(n), S: O(1); C++ long long
def max_alternating_sum(nums):
    # best sum of a picked subsequence of even len / of odd len
    even = 0
    odd = 0
    for num in nums:
        new_odd = max(odd, even + num)
        even = max(even, odd - num)
        odd = new_odd
    return odd


# ==================== follow-up 5 ====================
# at most k transactions (LC 188) -> states buy[j] / sell[j] per j <= k


# T: O(n * k), S: O(k)
def max_profit_k(k, prices):
    # buy[j] / sell[j] = best cash while holding / after selling in transaction j
    buy = [float("-inf")] * (k + 1)
    sell = [0] * (k + 1)
    for price in prices:
        for j in range(1, k + 1):
            buy[j] = max(buy[j], sell[j - 1] - price)
            sell[j] = max(sell[j], buy[j] + price)
    return sell[k]


# ==================== follow-up 6 ====================
# cooldown after a sale (LC 309) -> three states: holding, just sold, resting


# T: O(n), S: O(1)
def max_profit_cooldown(prices):
    holding = float("-inf")
    sold = float("-inf")
    resting = 0
    for price in prices:
        new_sold = holding + price
        # a buy is only allowed from resting, so the day after a sale is skipped
        holding = max(holding, resting - price)
        resting = max(resting, sold)
        sold = new_sold
    return max(sold, resting)


# ==================== follow-up 7 ====================
# transaction fee (LC 714) -> two states hold / cash; pay the fee on each sale


# T: O(n), S: O(1)
def max_profit_fee(prices, fee):
    hold = float("-inf")
    cash = 0
    for price in prices:
        hold = max(hold, cash - price)
        cash = max(cash, hold + price - fee)
    return cash


# ==================== tests ====================


def test(label, prices, want):
    ok = max_profit(prices) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("basic", [3, 1, 4, 2], 3)
    test("late-min", [2, 5, 1, 3], 3)
    test("falling", [3, 2, 1], 0)
    test("one-day", [5], 0)


main()

# follow-up:
# 1. unlimited transactions (LC 122) -> add every positive day-to-day rise
# 2. strictly larger later, -1 if none (LC 2016) -> same scan; start best at -1
# 3. max subarray (LC 53) -> 13-dp/16-maximum-subarray
# 4. max alternating subsequence sum (LC 1911) -> two states even / odd; answer = odd
# 5. at most k transactions (LC 188) -> states buy[j] / sell[j] per j <= k, O(n * k)
# 6. cooldown after a sale (LC 309) -> three states: holding, just sold, resting
# 7. transaction fee (LC 714) -> two states hold / cash; pay the fee on each sale
