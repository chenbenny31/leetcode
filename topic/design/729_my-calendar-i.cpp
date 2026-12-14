// LC 729 My Calendar I (Medium) — ordered map, check neighbours
// book(startTime, endTime) adds the half-open event [startTime, endTime) and returns
// true only if it overlaps no booked event
//
// clarify:
// touching events [10, 20) and [20, 30) -> no overlap
// rejected booking -> calendar unchanged
// empty event (start = end) -> not expected (LC: start < end)

#include <iostream>
#include <string>
#include <map>

using std::cout;
using std::map;
using std::prev;
using std::string;

// core idea: map start -> end of disjoint events; only the two neighbours can overlap
// T: O(log n) per book, S: O(n)
class MyCalendar {
    // start -> end of each booked event; events are disjoint, so ends are sorted too
    map<int, int> events;

public:
    // T: O(log n)
    bool book(int startTime, int endTime) {
        auto nxt = events.lower_bound(startTime);   // first event starting at or after
        if (nxt != events.end() && nxt->first < endTime) { return false; }
        if (nxt != events.begin() && prev(nxt)->second > startTime) { return false; }
        events[startTime] = endTime;
        return true;
    }
};

void check(bool ok, const string& label) {
    cout << label << (ok ? " PASS\n" : " FAIL\n");
}

int main() {
    MyCalendar c;
    check(c.book(10, 20), "first");
    check(!c.book(15, 25), "overlap-tail");
    check(c.book(20, 30) && c.book(5, 10), "adjacent");
    check(!c.book(0, 40), "enclosing");
}
