// LC 148 Sort List (Medium) — bottom-up merge sort
// sort a singly linked list ascending
//
// clarify:
// empty or one node -> returned as is
// dup values -> the left run wins ties, so the sort is stable
// node values -> not changed, nodes are relinked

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

// core idea: cut off the first n nodes of head and return the rest
// T: O(n), S: O(1)
ListNode* split(ListNode* head, int n) {
    for (int i = 1; head && i < n; i++) {
        head = head->next;
    }

    if (!head) { return nullptr; }
    ListNode* rest = head->next;
    head->next = nullptr;
    return rest;
}

// core idea: merge sorted a and b after tail; return the last node
// T: O(|a| + |b|), S: O(1)
ListNode* mergeOnto(ListNode* a, ListNode* b, ListNode* tail) {
    while (a && b) {
        if (a->val <= b->val) {
            tail->next = a;
            a = a->next;
        } else {
            tail->next = b;
            b = b->next;
        }

        tail = tail->next;
    }

    tail->next = a ? a : b;
    while (tail->next) {
        tail = tail->next;
    }

    return tail;
}

// core idea: merge runs of len 1, 2, 4, ... in place, no recursion stack
// T: O(L log L), S: O(1)
ListNode* sortList(ListNode* head) {
    int len = 0;
    for (ListNode* cur = head; cur; cur = cur->next) {
        len++;
    }

    ListNode dummy(0);
    dummy.next = head;

    for (int step = 1; step < len; step *= 2) {
        ListNode* tail = &dummy;   // last node of the part merged in this pass
        ListNode* cur = dummy.next;
        while (cur) {
            ListNode* left = cur;
            ListNode* right = split(left, step);
            cur = split(right, step);
            tail = mergeOnto(left, right, tail);
        }
    }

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

void test(const string& label, const vector<int>& vals, const vector<int>& want) {
    vector<ListNode> pool;
    cout << label << (toVec(sortList(build(pool, vals))) == want
                          ? " PASS\n" : " FAIL\n");
}

int main() {
    test("even-length", {4, 2, 1, 3}, {1, 2, 3, 4});
    test("odd-dups", {3, 1, 3, 2, 1}, {1, 1, 2, 3, 3});
    test("single", {1}, {1});
    test("empty", {}, {});
}

// follow-up:
// 1. O(n log n) time, O(1) memory -> bottom-up runs as in sortList, no recursion
