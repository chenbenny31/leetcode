# problem:
# LC 381 Insert Delete GetRandom O1 Duplicates Allowed
# Maintain a multiset supporting insert, remove and uniform random sampling

# clarify:
# duplicates -> sample by multiplicity

# design:
# dict val -> set of positions; move vals[-1] into the hole


import random


from collections import defaultdict


# T: O(1), S: O(n)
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


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    a = RandomizedCollection()
    test("insert", a.insert(3) and (not a.insert(3)), True)
    test("remove", a.remove(3) and a.getRandom() == 3, True)
    test("missing", a.remove(7), False)


main()


# follow-up:
# 1. distinct only -> map each value to one index
# 2. related problem -> design/must/insert-delete-getrandom.py
