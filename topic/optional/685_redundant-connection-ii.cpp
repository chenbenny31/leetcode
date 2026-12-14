// LC 685 Redundant Connection II (Hard) — two parents + union-find
// a rooted tree plus one extra directed edge; return the edge to remove to get a rooted
// tree back
//
// clarify:
// several valid edges -> the one that comes last in edges
// edge [u, v] -> u is the parent of v
// nodes -> labeled 1..n, with n edges (given)
// input edges -> not changed

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;

// core idea: root of x, halving the path on the way up
// T: O(log V) amortized, S: O(1)
int find(vector<int>& parent, int x) {
    while (parent[x] != x) {
        parent[x] = parent[parent[x]];
        x = parent[x];
    }
    return x;
}

// core idea: union by size; false when a and b are already one group
// T: O(log V) amortized, S: O(1)
bool unite(vector<int>& parent, vector<int>& sz, int a, int b) {
    int ra = find(parent, a), rb = find(parent, b);
    if (ra == rb) { return false; }
    if (sz[ra] < sz[rb]) {
        parent[ra] = rb;
        sz[rb] += sz[ra];
    } else {
        parent[rb] = ra;
        sz[ra] += sz[rb];
    }
    return true;
}

// core idea: two parents -> skip the later edge; a cycle left blames the earlier one
// T: O(E log V), S: O(V)
vector<int> findRedundantDirectedConnection(vector<vector<int>>& edges) {
    int n = edges.size();
    vector<int> parent(n + 1, 0);   // parent[v] = first parent seen for v, 0 if none
    vector<int> first, second;      // the two edges into one node, in input order
    for (const auto& e : edges) {
        if (parent[e[1]] != 0) {
            first = {parent[e[1]], e[1]};
            second = e;
        } else {
            parent[e[1]] = e[0];
        }
    }

    // with no two-parent node, the answer is the edge that closes the cycle
    vector<int> uf(n + 1);          // union-find over edges, ignoring `second`
    vector<int> sz(n + 1, 1);       // sz[r] = nodes in the group rooted at r
    for (int i = 0; i <= n; i++) { uf[i] = i; }
    for (const auto& e : edges) {
        if (e == second) { continue; }
        if (!unite(uf, sz, e[0], e[1])) { return first.empty() ? e : first; }
    }

    return second;
}

void test(const string& label, vector<vector<int>> edges, const vector<int>& want) {
    bool ok = findRedundantDirectedConnection(edges) == want;
    cout << label << (ok ? " PASS\n" : " FAIL\n");
}

int main() {
    test("cycle-only", {{1, 2}, {2, 3}, {3, 1}}, {3, 1});
    test("two-parents-no-cycle", {{1, 3}, {2, 3}, {1, 2}}, {2, 3});
    test("two-parents-on-cycle", {{2, 1}, {3, 1}, {4, 2}, {1, 4}}, {2, 1});
    test("cycle-off-root", {{1, 2}, {2, 3}, {3, 4}, {4, 2}}, {4, 2});
}
