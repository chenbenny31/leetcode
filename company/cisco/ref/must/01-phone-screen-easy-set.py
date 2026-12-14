# 01 · Phone Screen Easy Set (Cisco phone screen 2026-11, Easy)
# Six independent warm-ups, each with its own base solution.

from collections import Counter


# ==================== (1) ====================
# Check whether a string reads the same both ways. Case and punctuation count.
# T: O(n), S: O(1)
def is_palindrome(text):
    left = 0
    right = len(text) - 1
    while left < right:
        if text[left] != text[right]:
            return False
        left += 1
        right -= 1
    return True


# ==================== (2) ====================
# Return values that occur exactly once, in input order.
# T: O(n), S: O(n)
def appear_once(nums):
    counts = Counter(nums)
    result = []
    for value in nums:
        if counts[value] == 1:
            result.append(value)
    return result


# ==================== (3) ====================
# Return the first letter seen twice, or the empty string if none repeats.
# T: O(n), S: O(num of distinct letters)
def first_repeated(text):
    seen = set()
    for char in text:
        if char in seen:
            return char
        seen.add(char)
    return ""


# ==================== (4) ====================
# Return the middle node, the second middle for even lengths, or None for an empty list.
class ListNode:
    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


# The slow pointer advances half as far as the fast pointer. T: O(n), S: O(1)
def middle_node(head):
    slow = head
    fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
    return slow


# ==================== (5) ====================
# Reverse in place and return the same list. T: O(n), S: O(1)
def reverse_string(chars):
    left = 0
    right = len(chars) - 1
    while left < right:
        chars[left], chars[right] = chars[right], chars[left]
        left += 1
        right -= 1
    return chars


# ==================== (6) ====================
# Check whether a string of brackets is balanced. Empty is valid.
# The top of the stack is the next closer we expect. T: O(n), S: O(n)
def is_valid(text):
    closers = {"(": ")", "[": "]", "{": "}"}
    expected = []
    for char in text:
        if char in closers:
            expected.append(closers[char])
        else:
            if not expected or expected.pop() != char:
                return False
    return not expected


# ==================== tests ====================
def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    test("palindrome", is_palindrome("racecar"), True)
    test("case-sensitive", is_palindrome("Aa"), False)
    test("empty-palindrome", is_palindrome(""), True)
    test("appear-once", appear_once([4, 1, 2, 1, 3, 4]), [2, 3])
    test("appear-once-empty", appear_once([]), [])
    test("first-twice", first_repeated("abccbaacz"), "c")
    test("no-repeat", first_repeated("abc"), "")

    last = ListNode(4)
    third = ListNode(3, last)
    second = ListNode(2, third)
    head = ListNode(1, second)
    test("middle-even", middle_node(head), third)
    third.next = None
    test("middle-odd", middle_node(head), second)
    test("middle-empty", middle_node(None), None)

    chars = list("cisco")
    test("same-list", reverse_string(chars) is chars, True)
    test("reverse-string", chars, list("ocsic"))
    test("nested-brackets", is_valid("([]{})"), True)
    test("wrong-closer", is_valid("(]"), False)
    test("closer-first", is_valid(")"), False)
    test("unclosed", is_valid("(("), False)
    test("empty-brackets", is_valid(""), True)


main()

# follow-up:
# 1. palindrome with mixed case and punctuation (LC 125) -> skip non-alnum, lowercase
# 2. palindrome after one deletion (LC 680) -> skip either end at the first mismatch
# 3. first unique char (LC 387) -> count first, return the first idx with count 1
# 4. middle without two pointers -> count the nodes, then walk len // 2 links
# 5. reverse words in place -> reverse the whole input, then each word
# 6. in C -> use a mutable char buffer and explicit indices
