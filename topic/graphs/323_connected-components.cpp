// LC 323 Number of Connected Components in an Undirected Graph (Medium) — DSU
// count the components of n nodes (0..n-1) given the undirected edges
//
// clarify:
// no edges -> n components
// dup edges, self-loops -> unite returns false, count unchanged
// labels -> 0..n-1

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

// core idea: start with n groups; every successful union merges two
// T: O(n + E * alpha(n)), S: O(n)
int countComponents(int n, const vector<vector<int>>& edges) {
    vector<int> parent(n);   // parent[x] = x's parent, a root points to itself
    vector<int> sz(n, 1);    // sz[r] = nodes in the group of root r
    for (int i = 0; i < n; i++) { parent[i] = i; }
    int comps = n;
    for (const auto& e : edges) {
        if (unite(parent, sz, e[0], e[1])) { comps--; }
    }

    return comps;
}

void test(const string& label, int n, const vector<vector<int>>& edges, int want) {
    cout << label << (countComponents(n, edges) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("two-groups", 5, {{0, 1}, {1, 2}, {3, 4}}, 2);
    test("no-edges", 3, {}, 3);
    test("cycle-merges-once", 3, {{0, 1}, {1, 2}, {2, 0}}, 1);
}
