# LC 380 Insert Delete GetRandom O(1) (Medium) — list + position dict, swap-pop
# insert(val) / remove(val) return whether the set changed; getRandom() = uniform random
# element; all O(1) average
#
# clarify:
# no dups -> it is a set; dups -> follow-up (LC 381)
# getRandom only when non-empty -> no empty check
# uniform over the cur elements -> dense list, no holes

import random
from collections import defaultdict


# core idea: dense list for random access + dict val -> position; remove = swap-pop
# T: O(1) average per op, S: O(n)
class RandomizedSet:
    def __init__(self):
        # the elements, in arbitrary order
        self.vals = []
        # pos_of[val] = its position in vals
        self.pos_of = {}

    def insert(self, val):
        if val in self.pos_of:
            return False
        self.pos_of[val] = len(self.vals)
        self.vals.append(val)
        return True

    def remove(self, val):
        if val not in self.pos_of:
            return False
        pos = self.pos_of[val]
        last = self.vals[-1]
        self.vals[pos] = last
        # before the del: val may be the last element itself
        self.pos_of[last] = pos
        self.vals.pop()
        del self.pos_of[val]
        return True

    def getRandom(self):
        return self.vals[random.randint(0, len(self.vals) - 1)]


# ==================== follow-up 1 ====================
# dups allowed (LC 381) -> dict val -> set of positions; move vals[-1] into the hole

class RandomizedCollection:
    def __init__(self):
        self.vals = []
        # pos_of[val] = every position of val in vals
        self.pos_of = defaultdict(set)

    # True if val was not there before
    def insert(self, val):
        was_new = len(self.pos_of[val]) == 0
        self.pos_of[val].add(len(self.vals))
        self.vals.append(val)
        return was_new

    def remove(self, val):
        if not self.pos_of[val]:
            return False
        # any position of val
        pos = self.pos_of[val].pop()
        last = self.vals[-1]
        self.vals[pos] = last
        # add before discard: pos may be the last position itself
        self.pos_of[last].add(pos)
        self.pos_of[last].discard(len(self.vals) - 1)
        self.vals.pop()
        return True

    def getRandom(self):
        return self.vals[random.randint(0, len(self.vals) - 1)]


# ==================== follow-up 3 ====================
# k distinct random elements -> first k steps of Fisher-Yates, keep pos_of in step

class SampleSet(RandomizedSet):
    # k <= size. T: O(k)
    def getRandomK(self, k):
        picked = []
        for i in range(k):
            j = random.randint(i, len(self.vals) - 1)
            self.vals[i], self.vals[j] = self.vals[j], self.vals[i]
            self.pos_of[self.vals[i]] = i
            self.pos_of[self.vals[j]] = j
            picked.append(self.vals[i])
        return picked


# ==================== tests ====================


def main():
    s = RandomizedSet()
    s.insert(1)
    s.insert(2)
    print("dup-insert-False", s.insert(1))
    print("remove-missing-False", s.remove(3))
    print("remove-first-True", s.remove(1))
    print("one-left-2", s.getRandom())


main()

# follow-up:
# 1. dups allowed (LC 381) -> dict val -> set of positions; move vals[-1] into the hole
# 2. better randomness -> C++: mt19937 + uniform_int_distribution (rand() % n is biased)
# 3. k distinct random elements -> first k steps of Fisher-Yates, keep pos_of in step
