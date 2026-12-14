// LC 45 Jump Game II (Medium) — BFS levels as ranges
// nums[i] is the max jump from idx i; return the min jumps to reach the last idx
//
// clarify:
// last idx unreachable -> cannot happen (given); not checked
// single element -> 0 jumps
// nums[i] = 0 -> fine as long as an earlier jump passes it

#include <iostream>
#include <vector>
#include <string>
#include <algorithm>

using std::cout;
using std::string;
using std::vector;
using std::max;

// core idea: each jump is a BFS level; at a level's end count a jump and widen it
// T: O(n), S: O(1)
int jump(const vector<int>& nums) {
    int n = nums.size();
    int jumps = 0;
    int curEnd = 0;   // last idx reachable with `jumps` jumps
    int far = 0;      // farthest idx reachable with `jumps + 1` jumps

    // stop before the last idx: landing on it needs no further jump
    for (int i = 0; i + 1 < n; i++) {
        far = max(far, i + nums[i]);
        if (i == curEnd) {
            jumps++;
            curEnd = far;
        }
    }

    return jumps;
}

void test(const string& label, const vector<int>& nums, int want) {
    cout << label << (jump(nums) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("two-jumps", {1, 3, 1, 1, 1}, 2);
    test("one-jump", {3, 0, 0, 0}, 1);
    test("single", {0}, 0);
}
