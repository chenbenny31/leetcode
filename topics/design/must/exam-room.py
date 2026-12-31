# problem:
# LC 855 Exam Room (Medium)
# n seats in a row; seat() takes the seat that maximizes the distance to the closest
# student (ties -> lowest position; seat 0 if the room is empty); leave(p) frees seat p

# clarify:
# seat() on a full room -> not given
# leave(p) -> p is always occupied
# C++ keeps the seats in a set; Python uses a sorted list + binary search

# design:
# sorted seats, scan the gaps
# the candidates are seat 0, the middle of each gap between neighbors, and seat n - 1


import heapq


# first position whose value is >= target
def lower_bound(nums, target):
    lo = 0
    hi = len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo


# T: O(p) seat and leave (C++ set: O(log p) leave), S: O(p), p = students seated
class ExamRoom:
    def __init__(self, n):
        # seats are 0..n-1
        self.n = n
        # occupied seats, sorted
        self.taken = []

    def seat(self):
        best_seat = 0
        if self.taken:
            # sitting at 0: distance to the first student
            best_dist = self.taken[0]
            prev = self.taken[0]
            for cur in self.taken:
                # sit in the middle of the gap (prev, cur)
                dist = (cur - prev) // 2
                # strict > keeps the lowest position on ties
                if dist > best_dist:
                    best_dist = dist
                    best_seat = prev + dist
                prev = cur
            # sitting at n - 1: distance to the last student
            last_dist = self.n - 1 - prev
            if last_dist > best_dist:
                best_seat = self.n - 1
        self.taken.insert(lower_bound(self.taken, best_seat), best_seat)
        return best_seat

    def leave(self, p):
        self.taken.pop(lower_bound(self.taken, p))


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    room = ExamRoom(8)
    test("first", room.seat(), 0)
    test("opposite", room.seat(), 7)
    test("middle", room.seat(), 3)
    test("tie", room.seat(), 5)
    room.leave(0)
    test("reuse", room.seat(), 0)
    test("next", room.seat(), 1)


main()


# ==================== follow-up 1 ====================
# O(log p) seat -> heap of gaps (-dist, seat), neighbor dicts, drop stale gaps lazily

class HeapExamRoom:
    def __init__(self, n):
        self.n = n
        # neighbors of each student; -1 and n are the two walls
        self.left = {n: -1}
        self.right = {-1: n}
        # (-dist, seat to take, left, right) for the gap between left and right
        self.heap = []
        self.push_gap(-1, n)

    def push_gap(self, left, right):
        if right - left < 2:
            return
        if left == -1:
            seat = 0
            # empty room: right = n, any large dist
            dist = right
        elif right == self.n:
            seat = self.n - 1
            dist = seat - left
        else:
            dist = (right - left) // 2
            seat = left + dist
        heapq.heappush(self.heap, (-dist, seat, left, right))

    def seat(self):
        while True:
            _, seat, left, right = heapq.heappop(self.heap)
            # stale if left and right are no longer neighbors
            if self.right.get(left) == right:
                break
        self.right[left] = seat
        self.right[seat] = right
        self.left[right] = seat
        self.left[seat] = left
        self.push_gap(left, seat)
        self.push_gap(seat, right)
        return seat

    def leave(self, p):
        left = self.left.pop(p)
        right = self.right.pop(p)
        # merge the two gaps around p
        self.right[left] = right
        self.left[right] = left
        self.push_gap(left, right)


# ==================== follow-up 2 ====================
# standalone: design/extend/maximize-distance-to-closest-person.py
# one query on a fixed row (LC 849) -> one scan: end gaps whole, inner gaps half

# seats[i] = 1 if taken; at least one taken and one free. T: O(n), S: O(1)
def max_dist_to_closest(seats):
    # the last taken seat so far
    prev = -1
    best = 0
    for i in range(len(seats)):
        if seats[i] == 1:
            if prev == -1:
                best = i
            else:
                best = max(best, (i - prev) // 2)
            prev = i
    return max(best, len(seats) - 1 - prev)
