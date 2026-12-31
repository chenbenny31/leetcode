# problem:
# LC 1146 Snapshot Array (Medium)
# zero-filled array with set(index, val), snap() returning the snap id, and
# get(index, snapId) = the value at index when that snap was taken

# clarify:
# get on a never-set index -> 0
# set twice before one snap -> the last one wins
# snap ids -> 0, 1, 2, ... in call order
# index / snapId out of range -> not expected (LC), not checked

# design:
# per-index history + binary search
# coalesce writes within one snapshot, then search for the last id <= snap_id


# T: O(1) amortized set and snap, O(log writes) get, S: O(length + writes)
class SnapshotArray:
    def __init__(self, length):
        self.version = 0
        self.history = [[(0, 0)] for _ in range(length)]

    def set(self, index, val):
        changes = self.history[index]
        if changes[-1][0] == self.version:
            changes.pop()
        changes.append((self.version, val))

    def snap(self):
        self.version += 1
        return self.version - 1

    def get(self, index, snap_id):
        changes = self.history[index]
        lo = 0
        hi = len(changes)
        while lo < hi:
            mid = (lo + hi) // 2
            if changes[mid][0] <= snap_id:
                lo = mid + 1
            else:
                hi = mid
        return changes[lo - 1][1]


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    a = SnapshotArray(2)
    a.set(0, 1)
    a.set(0, 4)
    version = a.snap()
    a.set(0, 5)
    test("snapshot", a.get(0, version), 4)
    test("unset", a.get(1, version), 0)


main()


# follow-up:
# 1. sparse array -> allocate histories on first write
# 2. range queries -> persistent segment tree
