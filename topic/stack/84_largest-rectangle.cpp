// LC 84 Largest Rectangle in Histogram (Hard) — monotonic stack
// bars of width 1 with the given heights; return the area of the largest rectangle
// inside the histogram
//
// clarify:
// empty heights -> return 0
// equal heights -> the earlier bar is popped, the later one covers the full width
// overflow -> the area is assumed to fit in int
// input -> taken by value, the caller's vector is not changed

#include <iostream>
#include <vector>
#include <string>
#include <algorithm>

using std::cout;
using std::string;
using std::vector;
using std::max;

// core idea: increasing stack of indices; popping a bar fixes both ends of its rectangle
// T: O(n), S: O(n)
int largestRectangleArea(vector<int> heights) {
    heights.push_back(0);   // sentinel: flushes every bar left on the stack
    int n = heights.size();
    vector<int> stk;        // indices with strictly increasing heights
    int best = 0;

    for (int i = 0; i < n; i++) {
        while (!stk.empty() && heights[stk.back()] >= heights[i]) {
            int h = heights[stk.back()];
            stk.pop_back();
            // the bar below on the stack is the first lower bar to the left
            int left = stk.empty() ? -1 : stk.back();
            best = max(best, h * (i - left - 1));
        }

        stk.push_back(i);
    }

    return best;
}

void test(const string& label, const vector<int>& heights, int want) {
    cout << label << (largestRectangleArea(heights) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("lc ex1", {2, 1, 5, 6, 2, 3}, 10);
    test("increasing", {2, 4}, 4);
    test("single", {1}, 1);
}
