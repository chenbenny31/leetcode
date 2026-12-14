# LC 967 Numbers With Same Consecutive Differences (Medium) — digit-by-digit BFS / DFS
# return every n-digit num (no leading 0) whose adjacent digits all differ by exactly k
#
# clarify:
# 2 <= n <= 9 -> results fit in int
# 0 <= k <= 9; k = 0 -> must not emit dup values
# output order -> any
# only the cnt for a huge n? -> follow-up (digit DP)


# core idea: BFS by len: start with 1..9, extend with last + k and last - k while it is
# still a digit
# T: O(9 * 2^n), S: O(9 * 2^n) (each num has <= 2 children per round)
def nums_same_consec_diff(n, k):
    # level = every valid num with the cur num of digits
    level = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    for _ in range(1, n):
        next_level = []
        for num in level:
            last = num % 10
            if last + k <= 9:
                next_level.append(num * 10 + last + k)
            # k == 0: last - k is the digit just appended, skip the dup
            if k > 0 and last - k >= 0:
                next_level.append(num * 10 + last - k)
        level = next_level
    return level


# ==================== follow-up 1 ====================
# stepping nums in [low, high] (LC 1215) -> same BFS, k = 1, from 0..9; stop above high

def stepping_numbers(low, high):
    out = []
    if low == 0:
        out.append(0)
    q = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    pos = 0
    # BFS order is increasing order
    while pos < len(q):
        num = q[pos]
        pos += 1
        if num > high:
            break
        if num >= low:
            out.append(num)
        last = num % 10
        if last > 0:
            q.append(num * 10 + last - 1)
        if last < 9:
            q.append(num * 10 + last + 1)
    return out


# ==================== follow-up 2 ====================
# sequential digits (LC 1291) -> start 1..9, append last + 1 while last < 9

def sequential_digits(low, high):
    out = []
    q = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    pos = 0
    while pos < len(q):
        num = q[pos]
        pos += 1
        if low <= num <= high:
            out.append(num)
        last = num % 10
        if last < 9:
            q.append(num * 10 + last + 1)
    return out


# ==================== follow-up 3 ====================
# lexicographical nums (LC 386) -> DFS from 1..9 appending 0..9 while <= n (preorder)

def lexical_order(n):
    out = []

    def dfs(num):
        if num > n:
            return
        out.append(num)
        for digit in range(10):
            dfs(num * 10 + digit)

    for first in range(1, 10):
        dfs(first)
    return out


# ==================== follow-up 5 ====================
# good nums: no 0, no repeat, no digit below both neighbors (Google) -> carry last 2

# every good num in [1, limit]
def good_numbers(limit):
    out = []

    # before / last = the two digits at the end of val, 0 = none
    def dfs(val, before, last, used):
        if val > limit:
            return
        if val > 0:
            out.append(val)
        for digit in range(1, 10):
            if used & (1 << digit):
                continue
            # last would be below both of its neighbors
            if before > last and digit > last:
                continue
            dfs(val * 10 + digit, last, digit, used | (1 << digit))

    dfs(0, 0, 0, 0)
    return out


# ==================== follow-up 7 ====================
# only the cnt, huge n -> digit DP over (pos, last digit, tight, started)

# num of values in [1, limit] whose adjacent digits differ by k. T: O(10 * digits)
def count_stepping(limit, k):
    digits = str(limit)
    size = len(digits)
    memo = {}

    def dfs(pos, last, tight, started):
        if pos == size:
            if started:
                return 1
            return 0
        key = (pos, last, tight, started)
        if key in memo:
            return memo[key]
        top = 9
        if tight:
            top = ord(digits[pos]) - ord("0")
        total = 0
        for digit in range(top + 1):
            next_tight = tight and digit == top
            if not started:
                # a 0 here is a leading zero, the num has not begun
                total += dfs(pos + 1, digit, next_tight, digit > 0)
            elif abs(digit - last) == k:
                total += dfs(pos + 1, digit, next_tight, True)
        memo[key] = total
        return total

    return dfs(0, 0, True, False)


# ==================== follow-up 8 ====================
# DFS version -> the num is the path: recurse on last + k and last - k

# S: O(n) besides the output
def nums_same_consec_diff_dfs(n, k):
    out = []

    def dfs(num, length):
        if length == n:
            out.append(num)
            return
        last = num % 10
        if last + k <= 9:
            dfs(num * 10 + last + k, length + 1)
        if k > 0 and last - k >= 0:
            dfs(num * 10 + last - k, length + 1)

    for first in range(1, 10):
        dfs(first, 1)
    return out


# ==================== tests ====================


def main():
    print("up-and-down-14..96", sorted(nums_same_consec_diff(2, 3)))
    print("k-zero-11..99-no-dups", sorted(nums_same_consec_diff(2, 0)))
    print("through-zero-909", nums_same_consec_diff(3, 9))


main()

# follow-up:
# 1. stepping nums in [low, high] (LC 1215) -> same BFS, k = 1, from 0..9; stop above high
# 2. sequential digits (LC 1291) -> start 1..9, append last + 1 while last < 9
# 3. lexicographical nums (LC 386) -> DFS from 1..9 appending 0..9 while <= n (preorder)
# 4. truncatable primes -> append a digit, keep the num only if prime: 08-count-primes
# 5. good nums: no 0, no repeat, no digit below both neighbors (Google) -> carry last 2
# 6. all nums <= n with property P -> if P holds for every prefix, grow valid prefixes
# 7. only the cnt, huge n -> digit DP over (pos, last digit, tight, started)
# 8. DFS version -> the num is the path: recurse on last + k and last - k
