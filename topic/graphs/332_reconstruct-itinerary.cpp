// LC 332 Reconstruct Itinerary (Hard) — Hierholzer Euler path
// use every ticket [from, to] once, starting at "JFK"; return the lexicographically
// smallest itinerary (one always exists)
//
// clarify:
// dup tickets -> each is used once (multiset)
// no valid itinerary -> not expected (LC guarantees one)
// lexical order -> compared airport by airport from "JFK"
// recursion depth -> number of tickets (LC: <= 300)

#include <iostream>
#include <vector>
#include <string>
#include <map>
#include <set>
#include <algorithm>

using std::cout;
using std::string;
using std::vector;
using std::map;
using std::multiset;
using std::reverse;

// appends cur once its tickets are used up, so dead ends land at the route's end
// T: O(E log E) over all calls, S: O(E)
void dfs(map<string, multiset<string>>& graph, const string& cur, vector<string>& route) {
    while (!graph[cur].empty()) {
        // take and burn the smallest remaining ticket out of cur
        string nxt = *graph[cur].begin();
        graph[cur].erase(graph[cur].begin());
        dfs(graph, nxt, route);
    }

    route.push_back(cur);
}

// core idea: Euler path: post-order DFS, smallest ticket first, then reverse
// T: O(E log E), S: O(V+E)
vector<string> findItinerary(const vector<vector<string>>& tickets) {
    map<string, multiset<string>> graph;   // graph[a] = unused destinations from a
    for (const auto& t : tickets) { graph[t[0]].insert(t[1]); }
    vector<string> route;                  // airports in reverse visiting order
    dfs(graph, "JFK", route);
    reverse(route.begin(), route.end());
    return route;
}

void test(const string& label, const vector<vector<string>>& tickets,
          const vector<string>& want) {
    cout << label << (findItinerary(tickets) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("smallest-first", {{"JFK", "B"}, {"JFK", "A"}, {"A", "JFK"}},
         {"JFK", "A", "JFK", "B"});
    test("dead-end-first", {{"JFK", "A"}, {"JFK", "B"}, {"B", "JFK"}},
         {"JFK", "B", "JFK", "A"});
    test("one-ticket", {{"JFK", "ZZZ"}}, {"JFK", "ZZZ"});
}
