// LC 104 Maximum Depth of Binary Tree (Easy) — post-order recursion
// return the num of nodes on the longest root-to-leaf path
//
// clarify:
// root null -> return 0
// single node -> 1
// depth is counted in -> nodes, not edges
// very deep tree -> recursion depth = h

#include <iostream>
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

// core idea: depth = 1 + the deeper child's depth
// T: O(n), S: O(h)
int maxDepth(TreeNode* root) {
    if (root == nullptr) { return 0; }
    return 1 + max(maxDepth(root->left), maxDepth(root->right));
}

void test(const string& label, TreeNode* root, int want) {
    cout << label << (maxDepth(root) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    TreeNode d(4), c(3, &d), b(2), a(1, &b, &c);
    test("right-deeper", &a, 3);

    TreeNode single(5);
    test("single", &single, 1);

    test("empty", nullptr, 0);
}
