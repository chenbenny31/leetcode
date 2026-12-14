// LC 947 Most Stones Removed with Same Row or Column (Medium) — union-find
// a stone can be removed if another stone left shares its row or column; return the
// max num of stones removable
//
// clarify:
// coordinates -> 0..10000, the node table has a fixed size
// two stones at one point -> assumed none
// single or isolated stone -> cannot be removed
// empty input -> 0

#include <iostream>
#include <vector>
#include <string>
#include <unordered_set>
#include <utility>

using std::cout;
using std::string;
using std::vector;
using std::unordered_set;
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

// core idea: unite each stone's row and col; every group shrinks to 1 -> stones - groups
// T: O(N * alpha), S: O(N) — N stones, plus 20002 fixed row / col nodes
int removeStones(vector<vector<int>>& stones) {
    // rows are nodes 0..10000, columns are nodes 10001..20001
    vector<int> parent(20002);   // parent[x] = next node toward x's root
    vector<int> sz(20002, 1);    // sz[r] = nodes in the group rooted at r
    for (int i = 0; i < 20002; i++) { parent[i] = i; }
    for (const auto& s : stones) { unite(parent, sz, s[0], s[1] + 10001); }

    unordered_set<int> groups;   // roots of the groups that hold at least one stone
    for (const auto& s : stones) { groups.insert(find(parent, s[0])); }
    return stones.size() - groups.size();
}

void test(const string& label, vector<vector<int>> stones, int want) {
    cout << label << (removeStones(stones) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("one-group-chain", {{0, 0}, {0, 1}, {1, 1}, {1, 2}}, 3);
    test("isolated-stones", {{0, 0}, {1, 1}, {2, 2}}, 0);
    test("two-groups", {{0, 0}, {0, 1}, {5, 5}, {5, 6}}, 2);
    test("single", {{3, 4}}, 0);
}
