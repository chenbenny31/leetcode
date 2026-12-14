// LC 133 Clone Graph (Medium) — BFS with original -> clone map
// return a deep copy of a connected undirected graph, given a node
//
// clarify:
// node null -> return null
// cycles -> fine, each original is cloned once
// dup values -> fine, nodes are told apart by pointer
// ownership -> the caller frees the clones

#include <iostream>
#include <vector>
#include <string>
#include <queue>
#include <unordered_map>
#include <unordered_set>

using std::cout;
using std::string;
using std::vector;
using std::queue;
using std::unordered_map;
using std::unordered_set;

struct Node {
    int val;
    vector<Node*> neighbors;
    Node(int v) : val(v) {}
};

// core idea: clone a node when first seen, then wire clone to clone
// T: O(V+E), S: O(V)
Node* cloneGraph(Node* node) {
    if (node == nullptr) { return nullptr; }
    unordered_map<Node*, Node*> copy;   // original -> its clone; also visited
    queue<Node*> q;                     // originals whose edges are not copied yet
    copy[node] = new Node(node->val);
    q.push(node);

    while (!q.empty()) {
        Node* cur = q.front();
        q.pop();
        for (Node* nxt : cur->neighbors) {
            if (copy.count(nxt) == 0) {
                copy[nxt] = new Node(nxt->val);
                q.push(nxt);
            }

            copy[cur]->neighbors.push_back(copy[nxt]);
        }
    }

    return copy[node];
}

// nodes reachable from root in BFS order, for the test
// T: O(V+E), S: O(V)
vector<Node*> bfsOrder(Node* root) {
    vector<Node*> order;
    if (root == nullptr) { return order; }
    unordered_set<Node*> seen = {root};   // nodes already queued
    queue<Node*> q;
    q.push(root);

    while (!q.empty()) {
        Node* cur = q.front();
        q.pop();
        order.push_back(cur);
        for (Node* nxt : cur->neighbors) {
            if (seen.count(nxt) == 0) {
                seen.insert(nxt);
                q.push(nxt);
            }
        }
    }

    return order;
}

// same values and edges, but no node shared with the original
void test(const string& label, Node* root) {
    Node* copy = cloneGraph(root);
    vector<Node*> a = bfsOrder(root), b = bfsOrder(copy);
    int n = a.size();
    bool ok = n == (int)b.size();

    for (int i = 0; ok && i < n; i++) {
        ok = a[i] != b[i] && a[i]->val == b[i]->val &&
             a[i]->neighbors.size() == b[i]->neighbors.size();
        for (int k = 0; ok && k < (int)a[i]->neighbors.size(); k++) {
            ok = a[i]->neighbors[k]->val == b[i]->neighbors[k]->val;
        }
    }

    for (Node* x : b) { delete x; }
    cout << label << (ok ? " PASS\n" : " FAIL\n");
}

int main() {
    Node a(1), b(2), c(3), d(4);
    a.neighbors = {&b, &c};
    b.neighbors = {&a, &c};
    c.neighbors = {&a, &b, &d};
    d.neighbors = {&c};
    Node solo(7);

    test("cycle-with-tail", &a);
    test("single", &solo);
    test("null", nullptr);
}
