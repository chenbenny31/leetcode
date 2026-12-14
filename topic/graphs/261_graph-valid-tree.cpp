// LC 261 Graph Valid Tree (Medium) — union-find
// do n nodes (0..n-1) and the undirected edges form a tree?
//
// clarify:
// edge count != n - 1 -> false at once
// self-loop or dup edge -> false
// one node, no edges -> true
// disconnected -> false, it has a wrong edge count or a cycle

#include <iostream>
#include <vector>
#include <string>
#include <utility>

using std::cout;
using std::string;
using std::vector;
using std::swap;

// root of x's group, with path halving
// T: O(alpha(n)) amortized, S: O(1)
int find(vector<int>& parent, int x) {
    while (parent[x] != x) {
        parent[x] = parent[parent[x]];
        x = parent[x];
    }
    return x;
}

// union by size; false if a and b are already in one group
// T: O(alpha(n)) amortized, S: O(1)
bool unite(vector<int>& parent, vector<int>& sz, int a, int b) {
    int ra = find(parent, a);
    int rb = find(parent, b);
    if (ra == rb) { return false; }
    if (sz[ra] < sz[rb]) { swap(ra, rb); }
    parent[rb] = ra;
    sz[ra] += sz[rb];
    return true;
}

// core idea: exactly n - 1 edges and no cycle means a tree
// T: O(E * alpha(V)), S: O(V)
bool validTree(int n, const vector<vector<int>>& edges) {
    if ((int)edges.size() != n - 1) { return false; }
    vector<int> parent(n);   // parent[x] = x's parent, a root points to itself
    vector<int> sz(n, 1);    // sz[r] = nodes in the group of root r
    for (int i = 0; i < n; i++) { parent[i] = i; }
    for (const auto& e : edges) {
        if (!unite(parent, sz, e[0], e[1])) { return false; }
    }

    return true;
}

void test(const string& label, int n, const vector<vector<int>>& edges, bool want) {
    cout << label << (validTree(n, edges) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("path", 4, {{0, 1}, {1, 2}, {2, 3}}, true);
    test("cycle", 4, {{0, 1}, {1, 2}, {2, 0}}, false);
    test("disconnected", 3, {{0, 1}}, false);
    test("single", 1, {}, true);
}
