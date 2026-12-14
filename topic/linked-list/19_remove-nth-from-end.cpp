// LC 19 Remove Nth Node From End of List (Medium) — two pointers
// remove the n-th node from the end and return the head
//
// clarify:
// n -> 1..len assumed (given); not checked
// removing the head -> handled by the dummy node
// one node -> null
// removed node -> unlinked only, not freed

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

// core idea: keep fast n ahead; fast on the last node -> slow is just before target
// T: O(L), S: O(1)
ListNode* removeNthFromEnd(ListNode* head, int n) {
    ListNode dummy(0);
    dummy.next = head;
    ListNode* fast = &dummy;
    ListNode* slow = &dummy;   // node right before the one to remove
    for (int i = 0; i < n; i++) {
        fast = fast->next;
    }

    while (fast->next) {
        fast = fast->next;
        slow = slow->next;
    }

    slow->next = slow->next->next;
    return dummy.next;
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

vector<int> toVec(ListNode* head) {
    vector<int> out;
    for (ListNode* cur = head; cur; cur = cur->next) {
        out.push_back(cur->val);
    }
    return out;
}

void test(const string& label, const vector<int>& vals, int n, const vector<int>& want) {
    vector<ListNode> pool;
    cout << label << (toVec(removeNthFromEnd(build(pool, vals), n)) == want
                          ? " PASS\n" : " FAIL\n");
}

int main() {
    test("last", {1, 2, 3}, 1, {1, 2});
    test("head", {1, 2, 3}, 3, {2, 3});
    test("only-node", {1}, 1, {});
}
