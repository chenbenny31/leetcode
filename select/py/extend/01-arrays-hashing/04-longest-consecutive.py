# LC 128 Longest Consecutive Sequence (Medium) — hash set, count from run heads
# return len of longest run v, v + 1, ... whose values all appear in unsorted nums
#
# clarify:
# O(n) required? -> yes, so no sort
# dups -> count once
# negative values -> ok
# empty nums -> 0


# core idea: count up only from a num with no num - 1 (run head); each run walked once
# T: O(n), S: O(n) - inner loop starts only at heads, all inner steps sum to n
def longest_consecutive(nums):
    # distinct values of nums
    present = set(nums)
    best = 0
    for num in present:
        # not a head: its run is counted from a smaller value
        if num - 1 in present:
            continue
        run_len = 1
        while num + run_len in present:
            run_len += 1
        best = max(best, run_len)
    return best


# ==================== follow-up 1 ====================
# O(1) extra space, input may change -> sort, scan, skip equal neighbors; O(n log n)

# T: O(n log n), S: O(1) besides the sort
def longest_consecutive_sorted(nums):
    nums.sort()
    best = 0
    run_len = 0
    for i in range(len(nums)):
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        if i > 0 and nums[i] == nums[i - 1] + 1:
            run_len += 1
        else:
            run_len = 1
        best = max(best, run_len)
    return best


# ==================== follow-up 2 ====================
# return the run itself -> keep the head of the best run, output head .. head+best-1

# T: O(n), S: O(n)
def longest_run(nums):
    present = set(nums)
    best = 0
    best_head = 0
    for num in present:
        if num - 1 in present:
            continue
        run_len = 1
        while num + run_len in present:
            run_len += 1
        if run_len > best:
            best = run_len
            best_head = num
    run = []
    for val in range(best_head, best_head + best):
        run.append(val)
    return run


# ==================== follow-up 3 ====================
# nums arrive one at a time -> dict run end -> run len; join the runs on both sides

# T: O(1) per add, S: O(n)
class ConsecutiveStream:
    def __init__(self):
        # values added so far
        self.seen = set()
        # run_len[val] = len of the run val ends; only the two ends of a run are current
        self.run_len = {}
        self.best = 0

    # returns the longest run len after adding val
    def add(self, val):
        if val in self.seen:
            return self.best
        self.seen.add(val)
        left = self.run_len.get(val - 1, 0)
        right = self.run_len.get(val + 1, 0)
        total = left + 1 + right
        self.run_len[val] = total
        # the far ends of the joined run
        self.run_len[val - left] = total
        self.run_len[val + right] = total
        self.best = max(self.best, total)
        return self.best


# ==================== tests ====================


def test(label, nums, want):
    ok = longest_consecutive(nums) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("two-runs", [10, 3, 11, 1, 2, 12, 13], 4)
    test("dups", [2, 1, 2, 3], 3)
    test("negatives", [-1, 1, 0], 3)
    test("empty", [], 0)


main()

# follow-up:
# 1. O(1) extra space, input may change -> sort, scan, skip equal neighbors; O(n log n)
# 2. return the run itself -> keep the head of the best run, output head .. head+best-1
# 3. nums arrive one at a time -> dict run end -> run len; join the runs on both sides
