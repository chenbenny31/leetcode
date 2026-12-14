// LC 684 Redundant Connection (Medium) — union-find
// a tree on nodes 1..n plus one extra edge; return the extra edge, the last such edge
// in the input if several qualify
//
// clarify:
// labels -> 1..n with n = number of edges
// several removable edges -> the one last in the input
// no cycle -> {} (not an LC input)
// dup edge -> the second copy is returned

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

// core idea: the first edge whose ends are already connected closes the cycle
// T: O(E * alpha(V)), S: O(V)
vector<int> findRedundantConnection(const vector<vector<int>>& edges) {
    int n = edges.size();   // a tree on n nodes has n-1 edges, plus one extra
    vector<int> parent(n + 1);   // parent[x] = x's parent, a root points to itself
    vector<int> sz(n + 1, 1);    // sz[r] = nodes in the group of root r
    for (int i = 0; i < n + 1; i++) { parent[i] = i; }
    // every earlier cycle edge was accepted, so this is the last one in input order
    for (const auto& e : edges) {
        if (!unite(parent, sz, e[0], e[1])) { return e; }
    }

    return {};
}

void test(const string& label, const vector<vector<int>>& edges,
          const vector<int>& want) {
    cout << label << (findRedundantConnection(edges) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("triangle", {{1, 2}, {2, 3}, {1, 3}}, {1, 3});
    test("late-cycle", {{1, 2}, {2, 3}, {3, 4}, {4, 1}, {1, 5}}, {4, 1});
    test("two-nodes", {{1, 2}, {1, 2}}, {1, 2});
}
