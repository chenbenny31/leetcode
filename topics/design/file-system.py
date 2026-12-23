# problem:
# LC 1166 Design File System (Medium)
# createPath(path, value) succeeds only if the path is new and its parent exists;
# get(path) returns the value, or -1 if the path does not exist

# clarify:
# parent missing -> false, nothing is created
# path exists already -> false, value unchanged
# path format -> starts with '/', no trailing '/', never "" or "/" (LC)
# get on a missing path -> -1

# design:
# hash map of full paths
# map full path -> value; a new path needs its parent already in the map


# T: O(len) average per call, S: O(total len of paths)
class FileSystem:
    def __init__(self):
        self.values = {"": -1}

    def createPath(self, path, value):
        parent = path.rsplit("/", 1)[0]
        if path in self.values or parent not in self.values:
            return False
        self.values[path] = value
        return True

    def get(self, path):
        return self.values.get(path, -1)


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    fs = FileSystem()
    test("missing-parent", fs.createPath('/a/b', 3), False)
    test("create", fs.createPath("/a", 2) and fs.get("/a") == 2, True)
    test("duplicate", fs.createPath('/a', 4), False)


main()


# follow-up:
# 1. list children -> store a component trie
# 2. recursive delete -> detach the subtree from its parent
