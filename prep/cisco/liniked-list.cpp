#include <cstdlib>
#include <iostream>
#include <string>
#include <vector>

using std::cout;
using std::string;
using std::vector;
using std::malloc;
using std::free;

struct Node {
    int val;
    Node* next;
};

// reverse a singly linkedin, iter and recur

// iter: walk one step, point each node back, prev ends as new head
// T: O(n), S: O(1)
Node* reverseIter(Node* head) {
    Node* prev = nullptr;
    Node* cur = head;
    while (cur) {
        Node* nxt = cur->next;
        cur->next = prev;
        prev = cur;
        cur = nxt;
    }
    return prev;
}

// recur: rev the rest, then hang head
// T: O(n), S: O(n)
Node* reverseRecur(Node* head) {
    if (!head || !head->next) { return head; }
    Node* newHead = reverseRecur(head->next);
    head->next->next = head; // rev: nxt point to head
    head->next = nullptr; // head becomes tail
    return newHead;
}

// delete the 1st node with val, return the new head
// T: O(n), S: O(1)
Node* deleteValue(Node* head, int val) {
    if (!head) { return head; }
    if (head->val == val) {
        Node* rest = head->next;
        free(head);
        return rest;
    }

    Node* prev = head;
    while (prev->next && prev->next->val != val) { prev = prev->next; }
    if (prev->next) {
        Node* remove = prev->next;
        prev->next = remove->next;
        free(remove);
    }
    return head;
}

// del a node given ptr to it
// copy the next node into it and unlink the next one
// T: O(1), S: O(1)
void deleteGivenNode(Node* node) {
    Node* remove = node->next;
    node->val = remove->val;
    node->next = remove->next;
    free(remove);
}

// return true if list has cycle
// floyd's cycle detection, fast and slow pointer
// T: O(n), S: O(1)
bool hasCycle(Node* head) {
    Node* slow = head;
    Node* fast = head;
    while (fast && fast->next) {
        slow = slow->next;
        fast = fast->next->next;
        if (slow == fast) { return true; }
    }
    return false;
}


Node* build(const vector<int>& vals) {
    Node* head = nullptr;
    Node* tail = nullptr;

    for (int val : vals) {
        Node* node = (Node*)malloc(sizeof(Node));
        node->val = val;
        node->next = nullptr;
        if (!head) { head = node; }
        else { tail->next = node; }
        tail = node;
    }
    return head;
}

vector<int> toVec(Node* head) {
    vector<int> out;
    for (Node* cur = head; cur; cur = cur->next) {
        out.push_back(cur->val);
    }
    return out;
}

void freeList(Node* head) {
    while (head) {
        Node* nxt = head->next;
        free(head);
        head = nxt;
    }
}

void check(bool ok, const string& label) {
    cout << label << (ok ? " PASS\n" : " FAIL\n");
}

int main() {
    Node* list = reverseIter(build({1, 2, 3}));
    bool iterOk = toVec(list) == vector<int>({3, 2, 1});
    list = reverseRecur(list);
    check(iterOk && toVec(list) == vector<int>({1, 2, 3}), "reverse-both-ways");

    list = deleteValue(deleteValue(list, 1), 9);
    check(toVec(list) == vector<int>({2, 3}), "delete-head-and-missing");
    deleteGivenNode(list);
    check(toVec(list) == vector<int>({3}), "delete-given-node");

    bool noCycle = !hasCycle(list);
    list->next = list;
    check(noCycle && hasCycle(list), "cycle");
    list->next = nullptr;
    freeList(list);
    return 0;
}

