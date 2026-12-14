// LC 108 Convert Sorted Array to Binary Search Tree (Easy) — middle as root
// build a height-balanced BST (subtree heights differ by at most 1) from an ascending
// array
//
// clarify:
// empty nums -> return nullptr
// even len -> the right one of the two middles is the root
// several valid trees -> any balanced one is accepted
// ownership -> nodes are created with new, the caller frees them

#include <iostream>
#include <vector>
#include <string>
#include <algorithm>

using std::cout;
using std::string;
using std::vector;
using std::max;

struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int v = 0, TreeNode* l = nullptr, TreeNode* r = nullptr)
        : val(v), left(l), right(r) {}
};

// subtree over nums[lo, hi); a middle root keeps the two sides within 1 in size
// T: O(n), S: O(log n)
TreeNode* build(const vector<int>& nums, int lo, int hi) {
    if (lo >= hi) { return nullptr; }
    int mid = lo + (hi - lo) / 2;
    return new TreeNode(nums[mid], build(nums, lo, mid), build(nums, mid + 1, hi));
}

// core idea: middle element as root, recurse on both halves
// T: O(n), S: O(log n) stack
TreeNode* sortedArrayToBST(vector<int>& nums) {
    int n = nums.size();
    return build(nums, 0, n);
}

// Appends the subtree's values in inorder. T: O(n), S: O(h).
void inorder(TreeNode* root, vector<int>& out) {
    if (root == nullptr) { return; }
    inorder(root->left, out);
    out.push_back(root->val);
    inorder(root->right, out);
}

// height of a subtree, or -1 if some node has subtrees whose heights differ by over 1
// T: O(n), S: O(h).
int balancedHeight(TreeNode* root) {
    if (root == nullptr) { return 0; }
    int left = balancedHeight(root->left);
    int right = balancedHeight(root->right);
    if (left < 0 || right < 0 || left - right > 1 || right - left > 1) { return -1; }
    return 1 + max(left, right);
}

// Post-order delete of every node. T: O(n), S: O(h).
void freeTree(TreeNode* root) {
    if (root == nullptr) { return; }
    freeTree(root->left);
    freeTree(root->right);
    delete root;
}

void test(const string& label, vector<int> nums) {
    TreeNode* root = sortedArrayToBST(nums);
    vector<int> got;
    inorder(root, got);
    bool ok = got == nums && balancedHeight(root) >= 0;
    cout << label << (ok ? " PASS\n" : " FAIL\n");
    freeTree(root);
}

int main() {
    test("odd", {-5, -1, 0, 3, 8});
    test("even", {1, 2, 3, 4});
    test("single", {7});
    test("empty", {});
}
