// LC 41 First Missing Positive (Hard) — cyclic sort
// smallest positive integer missing from unsorted nums, in O(n) time and O(1) space
//
// clarify:
// may nums change -> yes, values are swapped in place
// negatives, zero, values > n -> left where they are
// dup values -> the home-slot check stops endless swapping
// empty input -> 1

#include <iostream>
#include <vector>
#include <string>
#include <utility>

using std::cout;
using std::string;
using std::vector;
using std::swap;

// core idea: put each v in [1, n] at idx v - 1; the first wrong slot is the answer
// T: O(n), S: O(1)
int firstMissingPositive(vector<int>& nums) {
    int n = nums.size();

    for (int i = 0; i < n; i++) {
        // each swap puts one value home for good: at most n swaps in total;
        // the home-slot check also stops a duplicate from swapping forever
        while (nums[i] >= 1 && nums[i] <= n && nums[nums[i] - 1] != nums[i]) {
            swap(nums[i], nums[nums[i] - 1]);
        }
    }

    for (int i = 0; i < n; i++) {
        if (nums[i] != i + 1) { return i + 1; }
    }

    return n + 1;
}

void test(const string& label, vector<int> nums, int want) {
    cout << label << (firstMissingPositive(nums) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("lc ex1", {1, 2, 0}, 3);
    test("lc ex2", {3, 4, -1, 1}, 2);
    test("all too big", {7, 8, 9}, 1);
    test("duplicate", {1, 1}, 2);
}
