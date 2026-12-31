# problem:
# LC 170 Two Sum III Data Structure Design
# Add numbers and check whether any two sum to a target

# clarify:
# equal values -> require two copies

# design:
# count each number and scan distinct complements on find


from collections import Counter


# T: O(1) add, O(d) find, S: O(d) for d distinct values
class TwoSum:
    def __init__(self):
        self.freq = Counter()

    def add(self, number):
        self.freq[number] += 1

    def find(self, value):
        for x in self.freq:
            y = value - x
            if y in self.freq and (x != y or self.freq[x] >= 2):
                return True
        return False


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    a = TwoSum()
    a.add(4)
    test("single", a.find(8), False)
    a.add(4)
    test("duplicate", a.find(8), True)


main()


# follow-up:
# 1. many queries -> update possible sums on each insert
# 2. related problem -> arrays-hashing/must/two-sum.py
