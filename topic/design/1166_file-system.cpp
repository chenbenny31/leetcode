// LC 1166 Design File System (Medium) — hash map of full paths
// createPath(path, value) succeeds only if the path is new and its parent exists;
// get(path) returns the value, or -1 if the path does not exist
//
// clarify:
// parent missing -> false, nothing is created
// path exists already -> false, value unchanged
// path format -> starts with '/', no trailing '/', never "" or "/" (LC)
// get on a missing path -> -1

#include <iostream>
#include <string>
#include <unordered_map>

using std::cout;
using std::string;
using std::unordered_map;

// core idea: map full path -> value; a new path needs its parent already in the map
// T: O(len) average per call, S: O(total len of paths)
class FileSystem {
    // full path -> value, for every path created so far
    unordered_map<string, int> values;

public:
    // the parent is the path up to the last '/'; "" is the root
    bool createPath(const string& path, int value) {
        if (values.count(path)) { return false; }
        string parent = path.substr(0, path.rfind('/'));
        if (!parent.empty() && !values.count(parent)) { return false; }
        values[path] = value;
        return true;
    }

    // T: O(len) average
    int get(const string& path) {
        auto it = values.find(path);
        if (it == values.end()) { return -1; }
        return it->second;
    }
};

void check(bool ok, const string& label) {
    cout << label << (ok ? " PASS\n" : " FAIL\n");
}

int main() {
    FileSystem fs;
    check(!fs.createPath("/a/b", 1), "missing-parent");
    check(fs.createPath("/a", 1) && fs.createPath("/a/b", 2), "nested");
    check(!fs.createPath("/a", 5), "duplicate");
    check(fs.get("/a/b") == 2 && fs.get("/c") == -1, "get");
}
