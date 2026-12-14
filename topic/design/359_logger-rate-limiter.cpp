// LC 359 Logger Rate Limiter (Easy) — hash map of next allowed time
// shouldPrintMessage(timestamp, message) is true only if the message was not printed
// in the last 10 seconds
//
// clarify:
// timestamps -> non-decreasing (LC), several messages may share one
// exactly 10 s after the last print -> prints again
// rejected call -> does not push the next time back
// memory -> entries are never evicted

#include <iostream>
#include <string>
#include <unordered_map>

using std::cout;
using std::string;
using std::unordered_map;

// core idea: map message -> first time it may print again
// T: O(len) average per call, S: O(total len of distinct messages)
class Logger {
    // message -> first timestamp it may print again (last printed + 10)
    unordered_map<string, int> nextOk;

public:
    // only a printed message moves its next time
    bool shouldPrintMessage(int timestamp, const string& message) {
        auto it = nextOk.find(message);
        if (it != nextOk.end() && timestamp < it->second) { return false; }
        nextOk[message] = timestamp + 10;
        return true;
    }
};

void check(bool ok, const string& label) {
    cout << label << (ok ? " PASS\n" : " FAIL\n");
}

int main() {
    Logger log;
    check(log.shouldPrintMessage(1, "foo"), "first");
    check(!log.shouldPrintMessage(10, "foo"), "too-soon");
    check(log.shouldPrintMessage(10, "bar"), "other-message");
    check(log.shouldPrintMessage(11, "foo"), "edge-11");
}
