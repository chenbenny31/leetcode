// LC 124 Binary Tree Maximum Path Sum (Hard) — post-order gains
// return the largest node-value sum over any path of connected nodes; the path need not
// pass through the root
//
// clarify:
// all values negative -> the largest single node
// single node -> its value
// empty tree -> assumed not to happen (>= 1 node); would return INT_MIN
// overflow -> path sums are assumed to fit in int

#include <iostream>
#include <climits>
#include <string>
#include <algorithm>

using std::cout;
using std::string;
using std::max;

struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v = 0, TreeNode* l = nullptr, TreeNode* r = nullptr)
        : val(v), left(l), right(r) {}
};

// best sum of a path going down from node; the path bending at node goes into best
// T: O(n), S: O(h)
int dfs(TreeNode* node, int& best) {
    if (node == nullptr) { return 0; }
    // clamp at 0: a negative side is left out of the path
    int left = max(0, dfs(node->left, best));
    int right = max(0, dfs(node->right, best));
    best = max(best, node->val + left + right);
    return node->val + max(left, right);
}

// core idea: post-order DFS returns a one-sided gain and records the two-sided sum
// T: O(n), S: O(h)
int maxPathSum(TreeNode* root) {
    int best = INT_MIN;   // best path sum seen so far
    dfs(root, best);
    return best;
}

void test(const string& label, TreeNode* root, int want) {
    cout << label << (maxPathSum(root) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    TreeNode a2(2), a3(3), a1(1, &a2, &a3);
    test("through-root", &a1, 6);

    TreeNode b3(3), bm1(-1), b6(6, &b3, &bm1), b4(4), bm5(-5, &b4, &b6);
    test("skip-root", &bm5, 9);

    TreeNode cm1(-1), cm2(-2), cm3(-3, &cm1, &cm2);
    test("all-negative", &cm3, -1);
}
