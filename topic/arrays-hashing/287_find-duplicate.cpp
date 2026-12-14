// LC 287 Find the Duplicate Number (Medium) — Floyd cycle detection
// nums has n + 1 values in [1, n] and one value repeats; find it without modifying
// nums, in O(1) extra space
//
// clarify:
// how often does it repeat -> possibly many times, not only twice
// may nums change -> no, both solutions only read it
// value range -> assumed [1, n], not checked

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;

// core idea: Floyd on i -> nums[i] from 0; the cycle entry is the repeated value
// T: O(n), S: O(1)
int findDuplicate(const vector<int>& nums) {
    // no value is 0, so idx 0 is outside the cycle
    int slow = 0, fast = 0;

    do {
        slow = nums[slow];
        fast = nums[nums[fast]];
    } while (slow != fast);
    // start-to-entry distance = meet-to-entry distance (mod cycle length)
    slow = 0;

    while (slow != fast) {
        slow = nums[slow];
        fast = nums[fast];
    }

    return slow;
}

// core idea: binary search on the value: over mid values in [1, mid] -> dup <= mid
// T: O(n log n), S: O(1)
int findDuplicateBinary(const vector<int>& nums) {
    int n = nums.size();   // values lie in [1, n - 1]
    int lo = 1, hi = n - 1;

    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        int cnt = 0;   // how many values are in [1, mid]
        for (int x : nums) {
            if (x <= mid) { cnt++; }
        }

        // pigeonhole: [1, mid] holds more than mid values only if the duplicate is there
        if (cnt <= mid) { lo = mid + 1; } else { hi = mid; }
    }

    return lo;
}

void test(const string& label, const vector<int>& nums, int want) {
    cout << label << (findDuplicate(nums) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("lc ex1", {1, 3, 4, 2, 2}, 2);
    test("lc ex2", {3, 1, 3, 4, 2}, 3);
    test("all same", {3, 3, 3, 3}, 3);
}

// follow-up:
// 1. binary search instead of Floyd -> search the value, count nums <= mid
