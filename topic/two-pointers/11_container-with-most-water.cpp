// LC 11 Container With Most Water (Medium) — two pointers
// pick two lines i < j that maximize (j - i) * min(height[i], height[j])
//
// clarify:
// fewer than 2 lines -> return 0
// equal heights at both ends -> the right pointer moves
// overflow -> the area is assumed to fit in int

#include <iostream>
#include <vector>
#include <string>
#include <algorithm>

using std::cout;
using std::string;
using std::vector;
using std::max;
using std::min;

// core idea: the shorter line caps every narrower pair that uses it, so discard it
// T: O(n), S: O(1)
int maxArea(const vector<int>& height) {
    int n = height.size();
    int lo = 0, hi = n - 1;
    int best = 0;

    while (lo < hi) {
        best = max(best, (hi - lo) * min(height[lo], height[hi]));
        if (height[lo] < height[hi]) {
            lo++;
        } else {
            hi--;
        }
    }

    return best;
}

void test(const string& label, const vector<int>& height, int want) {
    cout << label << (maxArea(height) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("lc ex1", {1, 8, 6, 2, 5, 4, 8, 3, 7}, 49);
    test("two lines", {1, 1}, 1);
}
