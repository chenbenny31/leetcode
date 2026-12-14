// LC 704 Binary Search (Easy) — lower bound
// idx of target in sorted distinct nums, or -1, in O(log n)
//
// clarify:
// dup values -> assumed none
// target absent -> -1
// empty input -> -1

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;

// core idea: first idx with nums[idx] >= target, then check it is target
// T: O(log n), S: O(1)
int search(const vector<int>& nums, int target) {
    int n = nums.size();
    int lo = 0;
    int hi = n;
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        if (nums[mid] < target) {
            lo = mid + 1;
        } else {
            hi = mid;
        }
    }

    if (lo < n && nums[lo] == target) { return lo; }
    return -1;
}

void test(const string& label, const vector<int>& nums, int target, int want) {
    cout << label << (search(nums, target) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("middle", {2, 4, 6, 8}, 6, 2);
    test("missing", {2, 4, 6, 8}, 5, -1);
    test("single", {3}, 3, 0);
    test("empty", {}, 3, -1);
}
