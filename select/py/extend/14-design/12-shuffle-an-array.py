# LC 384 Shuffle an Array (Medium) — randomness: Fisher-Yates
# reset() returns the original array; shuffle() returns a uniform random permutation
#
# clarify:
# uniform over all n! permutations -> Fisher-Yates, not swap-with-any
# dups in the array -> fine, positions are shuffled
# shuffle the stored copy or a fresh one? -> a fresh copy each call
# which random source? -> random here; C++: rand(), mt19937 in production

import random


# core idea: Fisher-Yates: for i = n - 1 down to 1, swap i with a uniform pick of 0..i;
# n * (n - 1) * ... * 1 = n! equally likely outcomes
# T: O(n) per call, S: O(n)
class Shuffler:
    def __init__(self, nums):
        # the array as given, never modified
        self.original = nums[:]

    def reset(self):
        return self.original[:]

    def shuffle(self):
        shuffled = self.original[:]
        for i in range(len(shuffled) - 1, 0, -1):
            # 0..i, not 0..n-1: position i itself must be a possible pick
            j = random.randint(0, i)
            shuffled[i], shuffled[j] = shuffled[j], shuffled[i]
        return shuffled


# ==================== follow-up 2 ====================
# random node of a stream (LC 382) -> reservoir: keep the i-th item with prob 1 / i

class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


# uniform over the list in one pass. T: O(n), S: O(1)
def random_node_val(head):
    seen = 0
    picked = 0
    while head:
        seen += 1
        if random.randint(1, seen) == 1:
            picked = head.val
        head = head.next
    return picked


# ==================== follow-up 3 ====================
# random position of a target (LC 398) -> reservoir over the matches

# -1 if target is absent. T: O(n), S: O(1)
def pick_position(nums, target):
    seen = 0
    picked = -1
    for i in range(len(nums)):
        if nums[i] == target:
            seen += 1
            if random.randint(1, seen) == 1:
                picked = i
    return picked


# ==================== follow-up 4 ====================
# weighted pick (LC 528) -> prefix sums of weights, upper_bound of a random point

# weights are positive ints. T: O(n) build, O(log n) pick
class WeightedPicker:
    def __init__(self, weights):
        # prefix[i] = sum of weights[0..i]
        self.prefix = []
        total = 0
        for weight in weights:
            total += weight
            self.prefix.append(total)

    def pickIndex(self):
        point = random.randint(0, self.prefix[-1] - 1)
        # first position whose prefix sum is > point
        lo = 0
        hi = len(self.prefix)
        while lo < hi:
            mid = (lo + hi) // 2
            if self.prefix[mid] <= point:
                lo = mid + 1
            else:
                hi = mid
        return lo


# ==================== follow-up 6 ====================
# rand10 from rand7 (LC 470) -> (rand7() - 1) * 7 + rand7() is 1..49, retry past 40

def rand7():
    return random.randint(1, 7)


def rand10():
    while True:
        val = (rand7() - 1) * 7 + rand7()
        if val <= 40:
            return (val - 1) % 10 + 1


# ==================== follow-up 7 ====================
# k items of a stream -> reservoir of size k: item i takes a random slot, prob k/i

# T: O(n), S: O(k)
def reservoir_sample(stream, k):
    picked = []
    seen = 0
    for val in stream:
        seen += 1
        if len(picked) < k:
            picked.append(val)
        else:
            slot = random.randint(0, seen - 1)
            if slot < k:
                picked[slot] = val
    return picked


# ==================== tests ====================


def check(label, ok):
    print(label, "PASS" if ok else "FAIL")


def main():
    cards = [1, 2, 3, 4, 5]
    shuffler = Shuffler(cards)
    shuffled = shuffler.shuffle()
    check("shuffle-is-permutation", sorted(shuffled) == cards)
    check("reset-returns-original", shuffler.reset() == cards)
    single = Shuffler([7])
    check("single", single.shuffle() == [7])


main()

# follow-up:
# 1. why is swapping i with any of 0..n-1 biased -> n^n paths, not a multiple of n!
# 2. random node of a stream (LC 382) -> reservoir: keep the i-th item with prob 1 / i
# 3. random position of a target (LC 398) -> reservoir over the matches
# 4. weighted pick (LC 528) -> prefix sums of weights, upper_bound of a random point
# 5. O(1) insert / delete / getRandom (LC 380) -> 05-insert-delete-getrandom
# 6. rand10 from rand7 (LC 470) -> (rand7() - 1) * 7 + rand7() is 1..49, retry past 40
# 7. k items of a stream -> reservoir of size k: item i takes a random slot, prob k/i
