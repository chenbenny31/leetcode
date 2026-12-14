// LC 540 Single Element in a Sorted Array (Medium) — binary search on idx parity
// the one value that appears once among pairs, in O(log n) time and O(1) space
//
// clarify:
// others -> assumed to appear exactly twice, so n is odd
// single at either end -> found
// n = 1 -> that value

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;

// core idea: pairs start at even idx before the single and at odd idx after it
// T: O(log n), S: O(1)
int singleNonDuplicate(const vector<int>& nums) {
    int n = nums.size();
    int lo = 0;
    int hi = n - 1;
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        if (mid % 2 == 1) { mid--; }
        if (nums[mid] == nums[mid + 1]) {
            lo = mid + 2;
        } else {
            hi = mid;
        }
    }

    return nums[lo];
}

void test(const string& label, const vector<int>& nums, int want) {
    cout << label << (singleNonDuplicate(nums) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("middle", {1, 1, 2, 3, 3}, 2);
    test("first", {1, 2, 2}, 1);
    test("last", {1, 1, 2, 2, 3}, 3);
    test("single", {7}, 7);
}
