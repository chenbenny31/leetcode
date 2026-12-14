# LC 23 Merge k Sorted Lists (Hard) — min-heap of list heads / divide and conquer
# merge k ascending linked lists into one ascending list, reusing nodes; return the head
#
# clarify:
# empty lists / k = 0 -> skip / return None
# dup vals -> kept
# reuse nodes or allocate? -> reuse
# ranges -> k <= 1e4, N <= 1e4 nodes total

import heapq


class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


# solution 1: min-heap of heads; also works for streams / iterators
# core idea: heap holds the cur head of each list; pop smallest, append, push its next
# T: O(N log k), S: O(k)
def merge_k_lists(lists):
    # heads[i] = next unmerged node of list i
    heads = lists[:]
    # (val, list_id) of each non-empty list's head, smallest val on top
    heap = []
    for i in range(len(heads)):
        if heads[i]:
            heapq.heappush(heap, (heads[i].val, i))
    dummy = ListNode(0)
    tail = dummy
    while heap:
        _, list_id = heapq.heappop(heap)
        tail.next = heads[list_id]
        tail = heads[list_id]
        heads[list_id] = heads[list_id].next
        # refill from the list we just took from
        if heads[list_id]:
            heapq.heappush(heap, (heads[list_id].val, list_id))
    return dummy.next


# merges two sorted lists, returns the head
def merge_two(left, right):
    dummy = ListNode(0)
    tail = dummy
    while left and right:
        if left.val <= right.val:
            tail.next = left
            left = left.next
        else:
            tail.next = right
            right = right.next
        tail = tail.next
    if left:
        tail.next = left
    else:
        tail.next = right
    return dummy.next


# solution 2: divide and conquer; no heap, less extra space
# core idea: merge each half of the lists, then merge the two results; log k levels
# T: O(N log k), S: O(log k) recursion
def merge_k_lists_divide(lists):
    # merges lists[lo..hi] (inclusive)
    def merge_range(lo, hi):
        if lo > hi:
            return None
        if lo == hi:
            return lists[lo]
        mid = (lo + hi) // 2
        left = merge_range(lo, mid)
        right = merge_range(mid + 1, hi)
        return merge_two(left, right)

    return merge_range(0, len(lists) - 1)


# ==================== follow-up 2 ====================
# O(1) extra space -> pair up iteratively: lists[i] with lists[i + step], step 1, 2, 4

# reuses the input array for the partial results. T: O(N log k), S: O(1)
def merge_k_lists_pairs(lists):
    k = len(lists)
    if k == 0:
        return None
    step = 1
    while step < k:
        for i in range(0, k - step, 2 * step):
            lists[i] = merge_two(lists[i], lists[i + step])
        step *= 2
    return lists[0]


# ==================== follow-up 3 ====================
# k sorted arrays / iterators -> same heap with (val, source_id, pos)

# T: O(N log k), S: O(k) besides output
def merge_k_arrays(arrays):
    heap = []
    for i in range(len(arrays)):
        if arrays[i]:
            heapq.heappush(heap, (arrays[i][0], i, 0))
    out = []
    while heap:
        val, source_id, pos = heapq.heappop(heap)
        out.append(val)
        if pos + 1 < len(arrays[source_id]):
            heapq.heappush(heap, (arrays[source_id][pos + 1], source_id, pos + 1))
    return out


# ==================== follow-up 5 ====================
# smallest range covering all lists (LC 632) -> same heap + cur max; advance the min

# [lo, hi] holding a num of every non-empty array. T: O(N log k), S: O(k)
def smallest_range(arrays):
    heap = []
    cur_max = float("-inf")
    for i in range(len(arrays)):
        heapq.heappush(heap, (arrays[i][0], i, 0))
        cur_max = max(cur_max, arrays[i][0])
    best_lo = heap[0][0]
    best_hi = cur_max
    while True:
        val, list_id, pos = heapq.heappop(heap)
        if cur_max - val < best_hi - best_lo:
            best_lo = val
            best_hi = cur_max
        # the list holding the min ran out: no later range can cover it
        if pos + 1 == len(arrays[list_id]):
            return [best_lo, best_hi]
        nxt = arrays[list_id][pos + 1]
        cur_max = max(cur_max, nxt)
        heapq.heappush(heap, (nxt, list_id, pos + 1))


# ==================== follow-up 6 ====================
# design Twitter feed (LC 355) -> k-way merge of followees' tweets, max-heap by time

class Twitter:
    def __init__(self):
        # tweets[user] = (time, tweet_id), oldest first
        self.tweets = {}
        # follows[user] = users that user follows
        self.follows = {}
        self.time = 0

    def postTweet(self, user_id, tweet_id):
        if user_id not in self.tweets:
            self.tweets[user_id] = []
        self.tweets[user_id].append((self.time, tweet_id))
        self.time += 1

    # the 10 latest tweets of the user and the followees. O(F + 10 log F)
    def getNewsFeed(self, user_id):
        users = [user_id]
        for followee in self.follows.get(user_id, set()):
            users.append(followee)
        # (-time, user, pos): the newest tweet on top
        heap = []
        for user in users:
            if user in self.tweets:
                pos = len(self.tweets[user]) - 1
                heapq.heappush(heap, (-self.tweets[user][pos][0], user, pos))
        feed = []
        while heap and len(feed) < 10:
            _, user, pos = heapq.heappop(heap)
            feed.append(self.tweets[user][pos][1])
            if pos > 0:
                heapq.heappush(heap, (-self.tweets[user][pos - 1][0], user, pos - 1))
        return feed

    def follow(self, follower_id, followee_id):
        if follower_id == followee_id:
            return
        if follower_id not in self.follows:
            self.follows[follower_id] = set()
        self.follows[follower_id].add(followee_id)

    def unfollow(self, follower_id, followee_id):
        if follower_id in self.follows:
            self.follows[follower_id].discard(followee_id)


# ==================== follow-up 7 ====================
# k-th smallest in a sorted matrix (LC 378) -> same heap over row heads, pop k times

# rows and cols ascending, 1 <= k <= n * n. T: O(k log n), S: O(n)
def kth_smallest_matrix(matrix, k):
    heap = []
    for r in range(min(len(matrix), k)):
        heapq.heappush(heap, (matrix[r][0], r, 0))
    for _ in range(k - 1):
        _, r, c = heapq.heappop(heap)
        if c + 1 < len(matrix[r]):
            heapq.heappush(heap, (matrix[r][c + 1], r, c + 1))
    return heap[0][0]


# ==================== tests ====================


# one list per row
def build_lists(rows):
    heads = []
    for row in rows:
        head = None
        for val in reversed(row):
            head = ListNode(val, head)
        heads.append(head)
    return heads


def to_list(head):
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


def test(label, rows, want):
    by_heap = to_list(merge_k_lists(build_lists(rows)))
    by_divide = to_list(merge_k_lists_divide(build_lists(rows)))
    ok = by_heap == want and by_divide == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("three-lists", [[1, 4], [2, 3], [0, 5]], [0, 1, 2, 3, 4, 5])
    test("dups-and-empty", [[1, 1], [], [1]], [1, 1, 1])
    test("single-list", [[2, 6, 9]], [2, 6, 9])
    test("no-lists", [], [])


main()

# follow-up:
# 1. merge two sorted lists (LC 21) -> merge_two above: dummy head, take the smaller head
# 2. O(1) extra space -> pair up iteratively: lists[i] with lists[i + step], step 1, 2, 4
# 3. k sorted arrays / iterators -> same heap with (val, source_id, pos)
# 4. external sort (inputs too big for memory) -> heap over k file readers, write chunks
# 5. smallest range covering all lists (LC 632) -> same heap + cur max; advance the min
# 6. design Twitter feed (LC 355) -> k-way merge of followees' tweets, max-heap by time
# 7. k-th smallest in a sorted matrix (LC 378) -> same heap over row heads, pop k times
