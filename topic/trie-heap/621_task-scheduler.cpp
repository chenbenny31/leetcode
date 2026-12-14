// LC 621 Task Scheduler (Medium) — count frames
// each task takes one unit and two runs of the same letter need at least n units
// between them; return the minimum total units
//
// clarify:
// chars -> uppercase A-Z only
// n = 0 -> the answer is the num of tasks
// empty tasks -> assumed not to happen (len >= 1); the formula breaks on it
// output -> the total only, not the schedule

#include <iostream>
#include <vector>
#include <string>
#include <algorithm>

using std::cout;
using std::string;
using std::vector;
using std::max;

// core idea: (maxf - 1) frames of width n + 1, plus a last row of the tasks tied at max
// T: O(num of tasks), S: O(1)
int leastInterval(vector<char>& tasks, int n) {
    int total = tasks.size();
    vector<int> cnt(26, 0);   // cnt[c] = occurrences of task 'A' + c
    for (char t : tasks) { cnt[t - 'A']++; }
    int maxf = 0;
    for (int f : cnt) { maxf = max(maxf, f); }
    int ties = 0;             // tasks that occur maxf times
    for (int f : cnt) {
        if (f == maxf) { ties++; }
    }

    int frames = (maxf - 1) * (n + 1) + ties;
    // other tasks fill idle slots; if they overflow the frames, no idle is needed
    return max(total, frames);
}

void test(const string& label, vector<char> tasks, int n, int want) {
    cout << label << (leastInterval(tasks, n) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("idle-needed", {'A', 'A', 'A', 'B'}, 2, 7);
    test("no-cooldown", {'A', 'A', 'B'}, 0, 3);
    test("ties-and-fill", {'A', 'A', 'B', 'B', 'C', 'D'}, 1, 6);
    test("single", {'Z'}, 5, 1);
}
