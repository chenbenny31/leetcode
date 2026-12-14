// LC 399 Evaluate Division (Medium) — weighted union-find
// given equations a / b = value, answer each query x / y, or -1.0 if it cannot be
// determined
//
// clarify:
// unknown variable -> -1.0, even for x / x
// no chain of equations between x and y -> -1.0
// repeated or contradicting equation -> ignored once a and b are in one group
// zero values -> assumed values > 0, ratios are divided by each other

#include <iostream>
#include <vector>
#include <string>
#include <unordered_map>
#include <cmath>
#include <utility>

using std::cout;
using std::string;
using std::vector;
using std::unordered_map;
using std::fabs;
using std::swap;

// weighted find with path compression; afterwards ratio[x] = x / root
// T: O(alpha) amortized, S: O(log V) recursion
int find(vector<int>& parent, vector<double>& ratio, int x) {
    if (parent[x] == x) { return x; }
    int p = parent[x];
    int root = find(parent, ratio, p);
    // ratio[p] is now p / root, so x / root = (x / p) * (p / root)
    ratio[x] *= ratio[p];
    parent[x] = root;
    return root;
}

// union by size given a / b = value; false when already one group
// T: O(alpha) amortized, S: O(1)
bool unite(vector<int>& parent, vector<int>& sz, vector<double>& ratio, int a, int b,
           double value) {
    int rootA = find(parent, ratio, a);
    int rootB = find(parent, ratio, b);
    if (rootA == rootB) { return false; }
    // rootA / rootB = (a / b) * (b / rootB) / (a / rootA)
    double rootRatio = value * ratio[b] / ratio[a];
    if (sz[rootA] > sz[rootB]) {
        swap(rootA, rootB);
        rootRatio = 1.0 / rootRatio;
    }
    parent[rootA] = rootB;
    ratio[rootA] = rootRatio;
    sz[rootB] += sz[rootA];
    return true;
}

// core idea: unite every equation; a query is the quotient of two ratios to one root
// T: O((E + Q) * alpha), S: O(V) besides the output
vector<double> calcEquation(vector<vector<string>>& equations, vector<double>& values,
                            vector<vector<string>>& queries) {
    int m = equations.size();
    unordered_map<string, int> id;   // variable name -> index
    for (const auto& eq : equations) {
        for (const auto& name : eq) {
            if (id.count(name) == 0) {
                int k = id.size();
                id[name] = k;
            }
        }
    }

    int v = id.size();
    vector<int> parent(v);      // parent[x] = next node toward x's root
    vector<double> ratio(v, 1.0);   // ratio[x] = x / parent[x]
    vector<int> sz(v, 1);           // sz[r] = variables in the group rooted at r
    for (int i = 0; i < v; i++) { parent[i] = i; }

    for (int i = 0; i < m; i++) {
        int a = id[equations[i][0]], b = id[equations[i][1]];
        unite(parent, sz, ratio, a, b, values[i]);
    }

    vector<double> result;

    for (const auto& q : queries) {
        if (id.count(q[0]) == 0 || id.count(q[1]) == 0) {
            result.push_back(-1.0);
            continue;
        }

        int x = id[q[0]], y = id[q[1]];
        if (find(parent, ratio, x) != find(parent, ratio, y)) {
            result.push_back(-1.0);
            continue;
        }

        result.push_back(ratio[x] / ratio[y]);
    }

    return result;
}

void test(const string& label, vector<vector<string>> equations, vector<double> values,
          vector<vector<string>> queries, const vector<double>& want) {
    vector<double> got = calcEquation(equations, values, queries);
    bool ok = got.size() == want.size();
    int n = want.size();
    for (int i = 0; ok && i < n; i++) {
        ok = fabs(got[i] - want[i]) < 1e-9;
    }

    cout << label << (ok ? " PASS\n" : " FAIL\n");
}

int main() {
    test("chain", {{"x", "y"}, {"y", "z"}}, {2.0, 4.0}, {{"x", "z"}, {"z", "x"}},
         {8.0, 0.125});
    test("two-groups", {{"x", "y"}, {"p", "q"}}, {2.0, 5.0}, {{"x", "q"}, {"q", "p"}},
         {-1.0, 0.2});
    test("unknown-var", {{"x", "y"}}, {3.0}, {{"x", "x"}, {"w", "w"}, {"x", "w"}},
         {1.0, -1.0, -1.0});
    test("join-late", {{"a", "b"}, {"c", "d"}, {"b", "d"}}, {2.0, 3.0, 5.0},
         {{"a", "c"}}, {10.0 / 3.0});
}
