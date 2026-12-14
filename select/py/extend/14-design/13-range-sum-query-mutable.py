# LC 307 Range Sum Query - Mutable (Medium) — Fenwick tree (binary indexed tree)
# update(index, val): nums[index] = val; sumRange(left, right): sum of nums[left..right]
#
# clarify:
# update assigns, does not add -> keep nums to turn it into a delta
# ratio of updates to queries -> both frequent, need O(log n) each
# negative values -> ok
# sum overflow -> assume it fits in a C++ int


# core idea: tree[i] covers the (i & -i) values ending at pos i; a point update and a
# prefix sum each touch one node per bit of the position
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
        lo = left + self.n
        hi = right + self.n + 1
        while lo < hi:
            # lo is a right child: take it and move past its parent
            if lo % 2 == 1:
                best = min(best, self.tree[lo])
                lo += 1
            if hi % 2 == 1:
                hi -= 1
                best = min(best, self.tree[hi])
            lo //= 2
            hi //= 2
        return best


# ==================== follow-up 3 ====================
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

    def sort(lo, hi):
        if hi - lo < 2:
            return 0
        mid = (lo + hi) // 2
        total = sort(lo, mid) + sort(mid, hi)
        i = lo
        j = mid
        for k in range(lo, hi):
            if i < mid and (j == hi or vals[i] <= vals[j]):
                buf[k] = vals[i]
                i += 1
            else:
                buf[k] = vals[j]
                j += 1
                # every value still in the left half is bigger than this one
                total += mid - i
        for k in range(lo, hi):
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
# 2D version (LC 308) -> BIT of BITs: two nested loops, 4-corner inclusion-exclusion

# T: O(log m * log n) update / sumRegion, S: O(m * n)
class NumMatrix:
    def __init__(self, matrix):
        rows = len(matrix)
        cols = len(matrix[0])
        self.vals = [[0] * cols for _ in range(rows)]
        self.tree = [[0] * (cols + 1) for _ in range(rows + 1)]
        for r in range(rows):
            for c in range(cols):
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

    # sum of the first rows x cols block
    def prefix(self, rows, cols):
        total = 0
        i = rows
        while i > 0:
            j = cols
            while j > 0:
                total += self.tree[i][j]
                j -= j & -j
            i -= i & -i
        return total

    def sumRegion(self, row1, col1, row2, col2):
        total = self.prefix(row2 + 1, col2 + 1) - self.prefix(row1, col2 + 1)
        return total - self.prefix(row2 + 1, col1) + self.prefix(row1, col1)


# ==================== follow-up 7 ====================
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


# ==================== tests ====================


def main():
    sums = NumArray([1, 3, 5, 7])
    print("whole-array-16", sums.sumRange(0, 3))
    print("inner-range-8", sums.sumRange(1, 2))
    sums.update(1, -2)
    print("after-update-minus-1-10", sums.sumRange(0, 1), sums.sumRange(1, 3))
    sums.update(3, 0)
    print("last-index-0-4", sums.sumRange(3, 3), sums.sumRange(0, 3))


main()

# follow-up:
# 1. min / max queries -> segment tree (min has no inverse, prefix subtraction fails)
# 2. range add + range sum -> segment tree with lazy tags
# 3. cnt smaller after self (LC 315) -> BIT over value ranks; scan from right, query, add
# 4. cnt inversions -> the same scan, or merge sort counting the cross pairs
# 5. range add + point query -> BIT over the diff array: add at left, take at right + 1
# 6. 2D version (LC 308) -> BIT of BITs: two nested loops, 4-corner inclusion-exclusion
# 7. immutable version (LC 303) -> plain prefix sums, O(1) per query
# 8. O(n) build -> add each node once into its parent i + (i & -i)
