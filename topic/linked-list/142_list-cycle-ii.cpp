// LC 142 Linked List Cycle II (Medium) — Floyd, two phases
// return the node where the cycle begins, or null
//
// clarify:
// no cycle or empty list -> null
// cycle back to head, or a node looping to itself -> both handled
// answer -> the node itself, not its value or idx
// list -> not changed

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

// core idea: after slow meets fast, walk from head and meeting point to the entry
// T: O(L), S: O(1)
ListNode* detectCycle(ListNode* head) {
    ListNode* slow = head;
    ListNode* fast = head;

    while (fast && fast->next) {
        slow = slow->next;
        fast = fast->next->next;
        if (slow != fast) { continue; }
        // head to entry a, entry to meet b, cycle c: a + b is a multiple of c,
        // so a = k * c - b and both one-step walkers reach the entry together
        ListNode* cur = head;
        while (cur != slow) {
            cur = cur->next;
            slow = slow->next;
        }

        return cur;
    }

    return nullptr;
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

// pos = idx the last node points back to, or -1 for no cycle
void test(const string& label, const vector<int>& vals, int pos) {
    vector<ListNode> pool;
    ListNode* head = build(pool, vals);
    if (pos >= 0) { pool.back().next = &pool[pos]; }
    ListNode* want = pos >= 0 ? &pool[pos] : nullptr;
    cout << label << (detectCycle(head) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("entry-middle", {1, 2, 3, 4, 5}, 2);
    test("entry-head", {1, 2}, 0);
    test("self-loop", {1, 2, 3}, 2);
    test("no-cycle", {1, 2, 3}, -1);
}
