// LC 502 IPO (Hard) — sort by capital + max-heap of profits
// starting with capital w, finish at most k projects (project i needs capital[i] and
// adds profits[i]); return the maximum capital
//
// clarify:
// nothing affordable -> stop early with the cur w
// k = 0 -> return w
// each project -> done at most once
// profits -> assumed >= 0; the final capital is assumed to fit in int

#include <iostream>
#include <vector>
#include <string>
#include <queue>
#include <algorithm>

using std::cout;
using std::string;
using std::vector;
using std::priority_queue;
using std::pair;
using std::sort;

// core idea: each round unlock affordable projects into a max-heap and take the best
// T: O((n + k) log n), S: O(n)
int findMaximizedCapital(int k, int w, vector<int>& profits, vector<int>& capital) {
    int n = profits.size();
    vector<pair<int, int>> projects;   // (capital needed, profit), ascending by capital

    for (int i = 0; i < n; i++) {
        projects.push_back({capital[i], profits[i]});
    }

    sort(projects.begin(), projects.end());
    priority_queue<int> affordable;    // profits of projects we can afford now
    int next = 0;

    for (int round = 0; round < k; round++) {
        while (next < n && projects[next].first <= w) {
            affordable.push(projects[next].second);
            next++;
        }

        if (affordable.empty()) { break; }
        w += affordable.top();
        affordable.pop();
    }

    return w;
}

void test(const string& label, int k, int w, vector<int> profits, vector<int> capital,
          int want) {
    cout << label << (findMaximizedCapital(k, w, profits, capital) == want
                          ? " PASS\n" : " FAIL\n");
}

int main() {
    test("unlock-chain", 2, 0, {1, 5, 3}, {0, 1, 2}, 6);
    test("k-limits", 1, 0, {2, 9}, {0, 0}, 9);
    test("unaffordable", 3, 1, {4, 4}, {5, 6}, 1);
    test("zero-k", 0, 3, {4}, {0}, 3);
}
