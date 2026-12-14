# LC 142 Linked List Cycle II (Medium) — Floyd slow / fast pointers
# return the node where the cycle begins, or None if there is no cycle
#
# clarify:
# extra space -> O(1) required
# modify the list? -> no
# empty / single node -> None unless self-loop
# return -> the node, not its position


class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


# core idea: slow +1, fast +2; if they meet, walk from head and from the meeting point at
# +1; the two walkers meet at the cycle entry
# T: O(n), S: O(1)
def detect_cycle(head):
    slow = head
    fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            # slow walked a + b, fast 2(a + b) -> a + b = multiple of cycle len,
            # so a steps from the meeting point land on the entry
            cur = head
            while cur != slow:
                cur = cur.next
                slow = slow.next
            return cur
    return None


# ==================== follow-up 1 ====================
# only detect a cycle (LC 141) -> return True at the first meeting

# T: O(n), S: O(1)
def has_cycle(head):
    slow = head
    fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True
    return False


# ==================== follow-up 2 ====================
# cycle len -> after meeting, step slow around until back at fast

# 0 when there is no cycle. T: O(n), S: O(1)
def cycle_len(head):
    slow = head
    fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            length = 1
            slow = slow.next
            while slow != fast:
                slow = slow.next
                length += 1
            return length
    return 0


# ==================== follow-up 3 ====================
# O(n) space ok -> set of visited nodes; the first repeat is the entry

# T: O(n), S: O(n)
def detect_cycle_set(head):
    seen = set()
    cur = head
    while cur:
        if cur in seen:
            return cur
        seen.add(cur)
        cur = cur.next
    return None


# ==================== follow-up 4 ====================
# find the duplicate (LC 287) -> pos i is a node, nums[i] its next; dup = cycle entry

# n + 1 nums in 1..n, the list is read only. T: O(n), S: O(1)
def find_duplicate(nums):
    slow = 0
    fast = 0
    while True:
        slow = nums[slow]
        fast = nums[nums[fast]]
        if slow == fast:
            break
    cur = 0
    while cur != slow:
        cur = nums[cur]
        slow = nums[slow]
    return cur


# ==================== follow-up 5 ====================
# happy number (LC 202) -> slow / fast on digit-square-sum; meet at != 1 -> False

def square_sum(n):
    total = 0
    while n > 0:
        digit = n % 10
        total += digit * digit
        n //= 10
    return total


# n >= 1; T: O(log n), S: O(1)
def is_happy(n):
    slow = n
    fast = square_sum(n)
    while slow != fast:
        slow = square_sum(slow)
        fast = square_sum(square_sum(fast))
    return slow == 1


# ==================== follow-up 6 ====================
# middle of list (LC 876) -> slow is at mid when fast hits the end

# even len -> the second of the two middle nodes. T: O(n), S: O(1)
def middle_node(head):
    slow = head
    fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow


# ==================== follow-up 7 ====================
# remove n-th from end (LC 19) -> two pointers n apart, start from a dummy

# 1 <= n <= list len. T: O(len), S: O(1)
def remove_nth_from_end(head, n):
    dummy = ListNode(0, head)
    lead = dummy
    for _ in range(n):
        lead = lead.next
    # trail stops on the node before the one to drop
    trail = dummy
    while lead.next:
        lead = lead.next
        trail = trail.next
    trail.next = trail.next.next
    return dummy.next


# ==================== tests ====================


# vals linked in order, the tail pointing at node pos (-1 = no cycle)
def test(label, vals, pos):
    nodes = []
    for val in vals:
        nodes.append(ListNode(val))
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    head = None
    if nodes:
        head = nodes[0]
    want = None
    if pos >= 0:
        nodes[-1].next = nodes[pos]
        want = nodes[pos]
    ok = detect_cycle(head) is want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("entry-middle", [1, 2, 3, 4, 5], 2)
    test("entry-head", [1, 2, 3], 0)
    test("self-loop", [1, 2, 3], 2)
    test("no-cycle", [1, 2, 3], -1)


main()

# follow-up:
# 1. only detect a cycle (LC 141) -> return True at the first meeting
# 2. cycle len -> after meeting, step slow around until back at fast
# 3. O(n) space ok -> set of visited nodes; the first repeat is the entry
# 4. find the duplicate (LC 287) -> pos i is a node, nums[i] its next; dup = cycle entry
# 5. happy number (LC 202) -> slow / fast on digit-square-sum; meet at != 1 -> False
# 6. middle of list (LC 876) -> slow is at mid when fast hits the end
# 7. remove n-th from end (LC 19) -> two pointers n apart, start from a dummy
# 8. palindrome (LC 234) / reorder (LC 143) -> mid, reverse 2nd half, compare / interleave
