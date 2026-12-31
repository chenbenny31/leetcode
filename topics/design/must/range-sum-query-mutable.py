# problem:
# LC 307 Range Sum Query - Mutable (Medium)
# update(index, val): nums[index] = val; sumRange(left, right): sum of nums[left..right]

# clarify:
# update assigns, does not add -> keep nums to turn it into a delta
# ratio of updates to queries -> both frequent, need O(log n) each
# negative values -> ok
# sum overflow -> assume it fits in a C++ int

# design:
# Fenwick tree (binary indexed tree)
# tree[i] covers the (i & -i) values ending at pos i; a point update and a prefix sum
# each touch one node per bit of the position


# T: O(log n) update / sumRange, O(n log n) build, S: O(n)
class NumArray:
    def __init__(self, nums):
        # cur values, to turn an assignment into a delta
        self.nums = [0] * len(nums)
        # 1-indexed; tree[i] = sum of the (i & -i) values ending at pos i
        self.tree = [0] * (len(nums) + 1)
        for i in range(len(nums)):
            self.update(i, nums[i])

    # sum of the first cnt values
    def prefix(self, cnt):
        total = 0
        i = cnt
        while i > 0:
            total += self.tree[i]
            i -= i & -i
        return total

    def update(self, index, val):
        delta = val - self.nums[index]
        self.nums[index] = val
        # every node whose range contains pos index + 1
        i = index + 1
        while i < len(self.tree):
            self.tree[i] += delta
            i += i & -i

    def sumRange(self, left, right):
        return self.prefix(right + 1) - self.prefix(left)


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    sums = NumArray([1, 3, 5, 7])
    test("whole", sums.sumRange(0, 3), 16)
    test("middle", sums.sumRange(1, 2), 8)
    sums.update(1, -2)
    test("updated", (sums.sumRange(0, 1), sums.sumRange(1, 3)), (-1, 10))
    sums.update(3, 0)
    test("bounds", (sums.sumRange(3, 3), sums.sumRange(0, 3)), (0, 4))


main()


# ==================== follow-up 1 ====================
# min / max queries -> segment tree (min has no inverse, prefix subtraction fails)

# T: O(log n) update / query, S: O(n)
class MinSegmentTree:
    def __init__(self, nums):
        self.n = len(nums)
        # leaves at n..2n-1, node i = min of nodes 2i and 2i + 1
        self.tree = [float("inf")] * (2 * self.n)
        for i in range(self.n):
            self.update(i, nums[i])

    def update(self, index, val):
        i = index + self.n
        self.tree[i] = val
        while i > 1:
            i //= 2
            self.tree[i] = min(self.tree[2 * i], self.tree[2 * i + 1])

    def min_range(self, left, right):
        best = float("inf")
        l = left + self.n
        r = right + self.n + 1
        while l < r:
            # l is a right child: take it and move past its parent
            if l % 2 == 1:
                best = min(best, self.tree[l])
                l += 1
            if r % 2 == 1:
                r -= 1
                best = min(best, self.tree[r])
            l //= 2
            r //= 2
        return best


# ==================== follow-up 3 ====================
# standalone: binary-search/extend/count-smaller-after-self.py
# cnt smaller after self (LC 315) -> BIT over value ranks; scan from right, query, add

# T: O(n log n), S: O(n)
def count_smaller(nums):
    # rank[val] = 1-based position among the distinct values
    rank = {}
    for val in sorted(nums):
        if val not in rank:
            rank[val] = len(rank) + 1
    # counts of the ranks seen so far, on the right of the cur position
    seen = NumArray([0] * len(rank))
    res = [0] * len(nums)
    for i in range(len(nums) - 1, -1, -1):
        pos = rank[nums[i]] - 1
        res[i] = seen.prefix(pos)
        seen.update(pos, seen.nums[pos] + 1)
    return res


# ==================== follow-up 4 ====================
# cnt inversions -> the same scan, or merge sort counting the cross pairs

# pairs i < j with nums[i] > nums[j]. T: O(n log n), S: O(n)
def count_inversions(nums):
    vals = nums[:]
    buf = [0] * len(vals)

    def sort(l, r):
        if r - l < 2:
            return 0
        mid = (l + r) // 2
        total = sort(l, mid) + sort(mid, r)
        i = l
        j = mid
        for k in range(l, r):
            if i < mid and (j == r or vals[i] <= vals[j]):
                buf[k] = vals[i]
                i += 1
            else:
                buf[k] = vals[j]
                j += 1
                # every value still in the left half is bigger than this one
                total += mid - i
        for k in range(l, r):
            vals[k] = buf[k]
        return total

    return sort(0, len(vals))


# ==================== follow-up 5 ====================
# range add + point query -> BIT over the diff array: add at left, take at right + 1

class RangeAddArray:
    def __init__(self, n):
        # 1-indexed BIT over diff[i] = val[i] - val[i - 1]
        self.tree = [0] * (n + 1)

    def add_at(self, index, delta):
        i = index + 1
        while i < len(self.tree):
            self.tree[i] += delta
            i += i & -i

    def add_range(self, left, right, delta):
        self.add_at(left, delta)
        # past the end: add_at does nothing
        self.add_at(right + 1, -delta)

    def get(self, index):
        total = 0
        i = index + 1
        while i > 0:
            total += self.tree[i]
            i -= i & -i
        return total


# ==================== follow-up 6 ====================
# standalone: design/extend/range-sum-query-2d-mutable.py
# 2D version (LC 308) -> BIT of BITs: two nested loops, 4-corner inclusion-exclusion

# T: O(log m * log n) update / sumRegion, S: O(m * n)
class NumMatrix:
    def __init__(self, matrix):
        m = len(matrix)
        n = len(matrix[0])
        self.vals = [[0] * n for _ in range(m)]
        self.tree = [[0] * (n + 1) for _ in range(m + 1)]
        for r in range(m):
            for c in range(n):
                self.update(r, c, matrix[r][c])

    def update(self, row, col, val):
        delta = val - self.vals[row][col]
        self.vals[row][col] = val
        i = row + 1
        while i < len(self.tree):
            j = col + 1
            while j < len(self.tree[0]):
                self.tree[i][j] += delta
                j += j & -j
            i += i & -i

    # sum of the first m x n block
    def prefix(self, m, n):
        total = 0
        i = m
        while i > 0:
            j = n
            while j > 0:
                total += self.tree[i][j]
                j -= j & -j
            i -= i & -i
        return total

    def sumRegion(self, row1, col1, row2, col2):
        total = self.prefix(row2 + 1, col2 + 1) - self.prefix(row1, col2 + 1)
        return total - self.prefix(row2 + 1, col1) + self.prefix(row1, col1)


# ==================== follow-up 7 ====================
# standalone: arrays-hashing/extend/range-sum-query.py
# immutable version (LC 303) -> plain prefix sums, O(1) per query

class ImmutableNumArray:
    def __init__(self, nums):
        # prefix[i] = sum of the first i values
        self.prefix = [0]
        for val in nums:
            self.prefix.append(self.prefix[-1] + val)

    def sumRange(self, left, right):
        return self.prefix[right + 1] - self.prefix[left]


# ==================== follow-up 8 ====================
# O(n) build -> add each node once into its parent i + (i & -i)

class FastBuildNumArray(NumArray):
    def __init__(self, nums):
        self.nums = nums[:]
        self.tree = [0] * (len(nums) + 1)
        for i in range(1, len(self.tree)):
            self.tree[i] += nums[i - 1]
            parent = i + (i & -i)
            if parent < len(self.tree):
                self.tree[parent] += self.tree[i]

# follow-up:
# 2. range add + range sum -> segment tree with lazy tags
