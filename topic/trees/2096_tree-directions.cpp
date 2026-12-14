// LC 2096 Step-By-Step Directions From a Binary Tree Node to Another (Medium) — LCA
// return the shortest path from startValue to destValue as 'L', 'R' and 'U' (to the
// parent) moves
//
// clarify:
// values -> assumed unique
// start or dest missing -> assumed both present
// start is an ancestor of dest -> no 'U' moves
// dest is an ancestor of start -> only 'U' moves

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

// fills path with the moves from node down to target; false if it is not in the subtree
// T: O(n), S: O(h)
bool dfs(TreeNode* node, int target, string& path) {
    if (node == nullptr) { return false; }
    if (node->val == target) { return true; }
    path.push_back('L');
    if (dfs(node->left, target, path)) { return true; }
    path.pop_back();

    path.push_back('R');
    if (dfs(node->right, target, path)) { return true; }
    path.pop_back();
    return false;
}

// core idea: drop the common prefix of the two root paths; go up for start, down for dest
// T: O(n), S: O(h) besides the answer
string getDirections(TreeNode* root, int startValue, int destValue) {
    string toStart;   // moves from the root to start
    string toDest;    // moves from the root to dest
    dfs(root, startValue, toStart);
    dfs(root, destValue, toDest);

    int a = toStart.size();
    int b = toDest.size();
    int common = 0;   // length of the shared prefix

    while (common < a && common < b && toStart[common] == toDest[common]) {
        common++;
    }

    return string(a - common, 'U') + toDest.substr(common);
}

void test(const string& label, TreeNode* root, int start, int dest, const string& want) {
    cout << label << (getDirections(root, start, dest) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    TreeNode n4(4), n5(5), n6(6), n7(7);
    TreeNode n2(2, &n4, &n5), n3(3, &n6, &n7), n1(1, &n2, &n3);

    test("via-root", &n1, 4, 7, "UURR");
    test("descend", &n1, 1, 5, "LR");
    test("ascend", &n1, 6, 3, "U");
    test("siblings", &n1, 4, 5, "UR");
}
