// LC 630 Course Schedule III (Hard) — sort by deadline + max-heap
// courses are {duration, lastDay}, taken one at a time; return how many can finish by
// their lastDay
//
// clarify:
// duration > lastDay -> that course is never counted
// finishing exactly on lastDay -> allowed
// equal deadlines -> any order
// input order -> any; courses is sorted in place

#include <iostream>
#include <string>
#include <vector>
#include <queue>
#include <algorithm>

using std::cout;
using std::string;
using std::vector;
using std::priority_queue;
using std::sort;

// core idea: take courses by deadline; on overshoot drop the longest one taken so far
// T: O(n log n), S: O(n)
int scheduleCourse(vector<vector<int>>& courses) {
    sort(courses.begin(), courses.end(),
         [](const vector<int>& a, const vector<int>& b) { return a[1] < b[1]; });
    priority_queue<int> taken;   // durations of the courses currently kept
    int total = 0;               // sum of the kept durations
    for (const auto& c : courses) {
        taken.push(c[0]);
        total += c[0];
        // dropping the longest keeps the count and frees the most time
        if (total > c[1]) {
            total -= taken.top();
            taken.pop();
        }
    }

    return taken.size();
}

void test(const string& label, vector<vector<int>> courses, int want) {
    cout << label << (scheduleCourse(courses) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("all-fit", {{2, 5}, {1, 2}}, 2);
    test("evict-earlier", {{5, 5}, {2, 6}, {2, 6}}, 2);
    test("too-long", {{5, 3}}, 0);
}
