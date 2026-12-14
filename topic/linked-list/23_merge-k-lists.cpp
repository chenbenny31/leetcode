// LC 23 Merge k Sorted Lists (Hard) — min-heap of list heads
// merge k sorted linked lists into one sorted list
//
// clarify:
// no lists, or all empty -> null
// some lists empty -> skipped
// equal values -> lower list idx first
// new nodes? -> none, the input nodes are relinked

#include <iostream>
#include <vector>
#include <string>
#include <queue>
#include <utility>

using std::cout;
using std::greater;
using std::pair;
using std::priority_queue;
using std::string;
using std::vector;

struct ListNode {
    int val;
    ListNode* next;
    ListNode(int x) : val(x), next(nullptr) {}
};

// core idea: heap holds each list's front; pop the smallest, push that list's next
// T: O(N log k) for N total nodes, S: O(k)
ListNode* mergeKLists(const vector<ListNode*>& lists) {
    int k = lists.size();
    vector<ListNode*> front = lists;   // front[i] = next unmerged node of list i
    // (value at front, list idx)
    priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> heap;

    for (int i = 0; i < k; i++) {
        if (front[i]) { heap.push({front[i]->val, i}); }
    }

    ListNode dummy(0);
    ListNode* tail = &dummy;   // last node of the merged list so far
    while (!heap.empty()) {
        int i = heap.top().second;
        heap.pop();
        tail->next = front[i];
        tail = tail->next;
        front[i] = front[i]->next;
        if (front[i]) { heap.push({front[i]->val, i}); }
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

void test(const string& label, const vector<vector<int>>& vals, const vector<int>& want) {
    int k = vals.size();
    vector<vector<ListNode>> pools(k);
    vector<ListNode*> lists;

    for (int i = 0; i < k; i++) {
        lists.push_back(build(pools[i], vals[i]));
    }

    cout << label << (toVec(mergeKLists(lists)) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("three-lists", {{1, 4}, {2, 5}, {0, 3}}, {0, 1, 2, 3, 4, 5});
    test("with-empty", {{}, {1, 1}, {}}, {1, 1});
    test("no-lists", {}, {});
}
