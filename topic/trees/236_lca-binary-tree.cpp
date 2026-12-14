// LC 236 Lowest Common Ancestor of a Binary Tree (Medium) — post-order
// return the lowest common ancestor of nodes p and q in a binary tree
//
// clarify:
// p is an ancestor of q -> return p, a node is its own ancestor
// only one of p, q in the tree -> that one is returned (both assumed present)
// matching -> by node pointer, so dup values are ok
// root null -> return nullptr

#include <iostream>
#include <string>

using std::cout;
using std::string;

struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v = 0, TreeNode* l = nullptr, TreeNode* r = nullptr)
        : val(v), left(l), right(r) {}
};

// core idea: return the p / q / LCA found below; a hit on both sides makes root the LCA
// T: O(n), S: O(h)
TreeNode* lowestCommonAncestor(TreeNode* root, TreeNode* p, TreeNode* q) {
    // hitting p or q stops the descent: the other one is either below it or elsewhere
    if (root == nullptr || root == p || root == q) { return root; }
    TreeNode* left = lowestCommonAncestor(root->left, p, q);
    TreeNode* right = lowestCommonAncestor(root->right, p, q);
    if (left != nullptr && right != nullptr) { return root; }
    return left != nullptr ? left : right;
}

void test(const string& label, TreeNode* root, TreeNode* p, TreeNode* q, TreeNode* want) {
    cout << label << (lowestCommonAncestor(root, p, q) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    TreeNode n4(4), n5(5), n6(6), n7(7);
    TreeNode n2(2, &n4, &n5), n3(3, &n6, &n7), n1(1, &n2, &n3);
    test("split-at-root", &n1, &n4, &n7, &n1);
    test("p-is-ancestor", &n1, &n2, &n5, &n2);
    test("sibling-leaves", &n1, &n6, &n7, &n3);
}
