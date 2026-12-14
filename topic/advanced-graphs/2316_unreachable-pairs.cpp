// LC 2316 Count Unreachable Pairs of Nodes in an Undirected Graph (Medium) — union-find
// n nodes and undirected edges; count the node pairs with no path between them
//
// clarify:
// pairs -> unordered, each counted once
// no edges -> n * (n - 1) / 2
// overflow -> long long, n = 100000 gives about 5e9
// dup edge or self loop -> unite returns false, no effect

#include <iostream>
#include <vector>
#include <string>
#include <utility>

using std::cout;
using std::string;
using std::vector;
using std::swap;

// Union-find root with path halving. T: O(alpha) amortized, S: O(1).
int find(vector<int>& parent, int x) {
    while (parent[x] != x) {
        parent[x] = parent[parent[x]];
        x = parent[x];
    }
    return x;
}

// Union by size; false when already one group. T: O(alpha) amortized, S: O(1).
bool unite(vector<int>& parent, vector<int>& sz, int a, int b) {
    int rootA = find(parent, a);
    int rootB = find(parent, b);
    if (rootA == rootB) { return false; }
    if (sz[rootA] < sz[rootB]) { swap(rootA, rootB); }
    parent[rootB] = rootA;
    sz[rootA] += sz[rootB];
    return true;
}

// core idea: union-find sizes; pair each component with the nodes not yet counted
// T: O((V+E) * alpha), S: O(V)
long long countPairs(int n, vector<vector<int>>& edges) {
    vector<int> parent(n);   // parent[x] = next node toward x's root
    vector<int> sz(n, 1);    // sz[r] = nodes in the component rooted at r
    for (int i = 0; i < n; i++) { parent[i] = i; }
    for (const auto& e : edges) { unite(parent, sz, e[0], e[1]); }

    long long result = 0;
    long long rest = n;       // nodes in components not yet counted

    for (int r = 0; r < n; r++) {
        // only roots carry a component size
        if (find(parent, r) != r) { continue; }
        rest -= sz[r];
        result += rest * sz[r];
    }

    return result;
}

void test(const string& label, int n, vector<vector<int>> edges, long long want) {
    cout << label << (countPairs(n, edges) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("no-edges", 4, {}, 6);
    test("connected", 3, {{0, 1}, {1, 2}}, 0);
    test("two-groups", 5, {{0, 1}, {2, 3}, {3, 4}}, 6);
    test("big-n", 100000, {}, 4999950000LL);
}
