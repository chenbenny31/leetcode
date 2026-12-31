# problem:
# LC 234 Palindrome Linked List (Easy)
# return true if the list reads the same both ways

# clarify:
# empty or one node -> true
# odd len -> the middle node is compared with itself
# input list -> left changed (second half reversed), not restored

# design:
# reverse the second half
# mid by slow / fast, reverse the 2nd half, compare


def reverse_list(head):
    prev = None
    cur = head
    while cur:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev


class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


# T: O(n), S: O(1); the 2nd half stays reversed, restore it if that matters
def is_palindrome_list(head):
    slow = head
    fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    # slow = first node of the 2nd half (the middle one when the len is odd)
    second = reverse_list(slow)
    first = head
    while second:
        if first.val != second.val:
            return False
        first = first.next
        second = second.next
    return True


def test(label, nums, want):
    head = None
    for val in reversed(nums):
        head = ListNode(val, head)
    ok = is_palindrome_list(head) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("even", [1, 2, 2, 1], True)
    test("odd", [1, 2, 3, 2, 1], True)
    test("not", [1, 2, 3], False)
    test("single", [7], True)


main()


# follow-up:
# 1. preserve input -> reverse the second half back before returning
# 2. O(n) time, O(1) space -> reverse the second half in place, as isPalindrome does
# 3. related problem -> linked-list/must/reverse-list.py
