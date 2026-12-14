// LC 234 Palindrome Linked List (Easy) — reverse the second half
// return true if the list reads the same both ways
//
// clarify:
// empty or one node -> true
// odd len -> the middle node is compared with itself
// input list -> left changed (second half reversed), not restored

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;

struct ListNode {
    int val;
    ListNode* next;
    ListNode(int x) : val(x), next(nullptr) {}
};

// core idea: reverse the second half in place, compare it with the first
// T: O(L), S: O(1)
bool isPalindrome(ListNode* head) {
    // to keep the input intact, reverse the second half back before returning
    ListNode* slow = head;
    ListNode* fast = head;

    while (fast && fast->next) {
        slow = slow->next;
        fast = fast->next->next;
    }

    // slow is the middle (odd len) or first node of the second half (even len)
    ListNode* back = nullptr;   // reversed second half
    while (slow) {
        ListNode* nxt = slow->next;
        slow->next = back;
        back = slow;
        slow = nxt;
    }

    ListNode* front = head;
    while (back) {
        if (front->val != back->val) { return false; }
        front = front->next;
        back = back->next;
    }

    return true;
}

ListNode* build(vector<ListNode>& pool, const vector<int>& vals) {
    int n = vals.size();
    pool.assign(n, ListNode(0));

    for (int i = 0; i < n; i++) {
        pool[i].val = vals[i];
        pool[i].next = i + 1 < n ? &pool[i + 1] : nullptr;
    }

    return n > 0 ? &pool[0] : nullptr;
}

void test(const string& label, const vector<int>& vals, bool want) {
    vector<ListNode> pool;
    cout << label << (isPalindrome(build(pool, vals)) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("even", {1, 2, 2, 1}, true);
    test("odd", {1, 2, 3, 2, 1}, true);
    test("not", {1, 2, 3}, false);
    test("single", {7}, true);
}

// follow-up:
// 1. O(n) time, O(1) space -> reverse the second half in place, as isPalindrome does
