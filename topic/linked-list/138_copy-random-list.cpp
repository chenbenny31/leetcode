// LC 138 Copy List with Random Pointer (Medium) — interleave copies
// deep-copy a list whose nodes also have a random pointer; no copied pointer may point
// into the original
//
// clarify:
// random null or pointing to its own node -> both handled
// empty list -> null
// original list -> woven during the copy, restored before return
// dup values -> fine, values are never used to match nodes

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;

struct Node {
    int val;
    Node* next;
    Node* random;
    Node(int x) : val(x), next(nullptr), random(nullptr) {}
};

// core idea: weave each copy after its original: copy random = original random->next
// T: O(L), S: O(1) beyond the copy
Node* copyRandomList(Node* head) {
    for (Node* cur = head; cur; cur = cur->next->next) {
        Node* copy = new Node(cur->val);
        copy->next = cur->next;
        cur->next = copy;
    }

    for (Node* cur = head; cur; cur = cur->next->next) {
        if (cur->random) { cur->next->random = cur->random->next; }
    }

    // unweave: restore the original and chain the copies
    Node dummy(0);
    Node* tail = &dummy;   // last node of the copied list
    for (Node* cur = head; cur; cur = cur->next) {
        Node* copy = cur->next;
        cur->next = copy->next;
        tail->next = copy;
        tail = copy;
    }

    return dummy.next;
}

// rnd[i] = idx that node i's random points to, or -1 for null
void test(const string& label, const vector<int>& vals, const vector<int>& rnd) {
    int n = vals.size();
    vector<Node> pool(n, Node(0));

    for (int i = 0; i < n; i++) {
        pool[i].val = vals[i];
        pool[i].next = i + 1 < n ? &pool[i + 1] : nullptr;
        pool[i].random = rnd[i] >= 0 ? &pool[rnd[i]] : nullptr;
    }

    Node* head = copyRandomList(n > 0 ? &pool[0] : nullptr);
    bool ok = true;
    Node* cur = head;

    for (int i = 0; i < n; i++) {
        if (!cur || cur == &pool[i] || cur->val != vals[i]) { ok = false; break; }
        // random must hit the copy of node rnd[i]: same value, but not the original
        if (rnd[i] < 0) {
            ok = ok && cur->random == nullptr;
        } else {
            ok = ok && cur->random && cur->random->val == vals[rnd[i]]
                 && cur->random != &pool[rnd[i]];
        }

        // the original list must be restored
        ok = ok && pool[i].next == (i + 1 < n ? &pool[i + 1] : nullptr);
        cur = cur->next;
    }

    ok = ok && cur == nullptr;
    cout << label << (ok ? " PASS\n" : " FAIL\n");

    while (head) {
        Node* nxt = head->next;
        delete head;
        head = nxt;
    }
}

int main() {
    test("random-links", {7, 13, 11}, {2, -1, 0});
    test("self-random", {5}, {0});
    test("empty", {}, {});
}
