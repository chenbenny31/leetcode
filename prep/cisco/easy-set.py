from collections import Counter

# check whether a str is palin, count case, punctuation 
# T: O(n), S: O(1)
def is_palindrome(s):
    left = 0
    right = len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True

# return vals occur only once, in input order
# T: O(n), S: O(n)
def appear_once(nums):
    counts = Counter(nums)
    result = []
    for num in nums:
        if counts[num] == 1:
            result.append(num)
    return result

# return the first letter occur twice, or empty string if none
# T: O(n), S: O(n)
def first_repeated(s):
    visited = set()
    for c in s:
        if c in visited:
            return c
        visited.add(c)
    return ""

# return the middle node, second if even, or None if empty
class ListNode:
    def __init__(self, val, next_node=None):
        self.val = val
        self.next = next_node

# slow ptr adv half as fast
# T: O(n), S: O(1)
def middle_node(head):
    slow = head
    fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
    return slow

# reverse a list of chars in place
# T: O(n), S: O(1)
def reverse_string(s):
    left = 0
    right = len(s) - 1
    while left < right:
        s[left], s[right] = s[right], s[left]
        left += 1
        right -= 1

# check is brackets is balanced, empty is valid, stack toby by next expect brack
# T: O(n), S: O(n)
def is_valid(s):
    pair = {
        "(": ")",
        "[": "]",
        "{": "}"
    }
    expect = []
    for c in s:
        if c in pair:
            expect.append(pair[c])
        else:
            if not expect or expect.pop() != c:
                return False
    return not expect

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
    reverse_string(chars)
    test("reverse-string", chars, list("ocsic"))
    test("nested-brackets", is_valid("([]{})"), True)
    test("wrong-closer", is_valid("(]"), False)
    test("closer-first", is_valid(")"), False)
    test("unclosed", is_valid("(("), False)
    test("empty-brackets", is_valid(""), True)

main()

# first uniq char -> count first, return the 1st fix with count 1
# reverse words in place -> reverse the whole input then each word
# in C: mutable char buffer and explicit indices

"""
#include <stdio.h>
#include <string.h>

void reverse_string(char text[]) {
    size_t len = strlen(text);
    for (size_t left = 0; left < len / 2; left++) {
        size_t right = len - 1 - left;
        char saved = text[left];
        text[left] = text[right];
        text[right] = saved;
    }
}
"""
