// LC 105 Construct Binary Tree from Preorder and Inorder Traversal (Medium) — recursion
// rebuild the tree from its preorder and inorder traversals
//
// clarify:
// dup values -> assumed none, the map is keyed by value
// empty traversals -> return nullptr
// the two arrays -> assumed to come from the same tree
// ownership -> nodes are created with new, the caller frees them

#include <iostream>
#include <vector>
#include <string>
#include <unordered_map>

using std::cout;
using std::string;
using std::vector;
using std::unordered_map;

struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v = 0, TreeNode* l = nullptr, TreeNode* r = nullptr)
        : val(v), left(l), right(r) {}
};

// subtree for inorder range [lo, hi); the next preorder value is its root
// T: O(n), S: O(h)
TreeNode* build(const vector<int>& preorder, const unordered_map<int, int>& inIndex,
                int& pre, int lo, int hi) {
    if (lo >= hi) { return nullptr; }
    TreeNode* node = new TreeNode(preorder[pre++]);
    int mid = inIndex.at(node->val);
    // left first: preorder lists the whole left subtree before the right one
    node->left = build(preorder, inIndex, pre, lo, mid);
    node->right = build(preorder, inIndex, pre, mid + 1, hi);
    return node;
}

// core idea: preorder gives each root, inorder splits left from right via a map
// T: O(n), S: O(n)
TreeNode* buildTree(vector<int>& preorder, vector<int>& inorder) {
    int n = inorder.size();
    unordered_map<int, int> inIndex;   // value -> its index in inorder

    for (int i = 0; i < n; i++) {
        inIndex[inorder[i]] = i;
    }

    int pre = 0;   // next unused position in preorder
    return build(preorder, inIndex, pre, 0, n);
}

// Same shape and values, compared recursively. T: O(n), S: O(h).
bool sameTree(TreeNode* a, TreeNode* b) {
    if (a == nullptr || b == nullptr) { return a == b; }
    return a->val == b->val && sameTree(a->left, b->left) && sameTree(a->right, b->right);
}

// Post-order delete of every node. T: O(n), S: O(h).
void freeTree(TreeNode* root) {
    if (root == nullptr) { return; }
    freeTree(root->left);
    freeTree(root->right);
    delete root;
}

void test(const string& label, vector<int> pre, vector<int> in, TreeNode* want) {
    TreeNode* got = buildTree(pre, in);
    cout << label << (sameTree(got, want) ? " PASS\n" : " FAIL\n");
    freeTree(got);
}

int main() {
    TreeNode n4(4), n3(3), n2(2, &n4), n1(1, &n2, &n3);
    test("mixed", {1, 2, 4, 3}, {4, 2, 1, 3}, &n1);

    TreeNode r3(3), r2(2, nullptr, &r3), r1(1, nullptr, &r2);
    test("right-chain", {1, 2, 3}, {1, 2, 3}, &r1);

    TreeNode single(8);
    test("single", {8}, {8}, &single);

    test("empty", {}, {}, nullptr);
}
