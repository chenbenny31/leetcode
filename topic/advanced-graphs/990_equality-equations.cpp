// LC 990 Satisfiability of Equality Equations (Medium) — union-find
// given strs "a==b" / "a!=b", can integers be assigned so that all of them hold?
//
// clarify:
// format -> 4 chars, one lowercase letter on each side
// "a!=a" -> false
// input order -> irrelevant, every "==" is applied before any "!=" check
// empty input -> true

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

// core idea: unite all "==" pairs first; then no "!=" pair may share a group
// T: O(N * alpha), S: O(1) — 26 letters
bool equationsPossible(vector<string>& equations) {
    vector<int> parent(26);   // parent[x] = next letter toward x's root
    vector<int> sz(26, 1);    // sz[r] = letters in the group rooted at r
    for (int i = 0; i < 26; i++) { parent[i] = i; }
    for (const auto& eq : equations) {
        if (eq[1] == '=') { unite(parent, sz, eq[0] - 'a', eq[3] - 'a'); }
    }

    for (const auto& eq : equations) {
        if (eq[1] == '!' && find(parent, eq[0] - 'a') == find(parent, eq[3] - 'a')) {
            return false;
        }
    }

    return true;
}

void test(const string& label, vector<string> equations, bool want) {
    cout << label << (equationsPossible(equations) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("transitive-clash", {"a==b", "b==c", "a!=c"}, false);
    test("separate-groups", {"a==b", "c==d", "a!=c"}, true);
    test("self-differs", {"a!=a"}, false);
    test("order-independent", {"a!=c", "a==b", "b==c"}, false);
}
