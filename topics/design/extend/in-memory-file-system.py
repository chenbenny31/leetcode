# problem:
# LC 588 Design In-Memory File System (Hard)
# ls (sorted entry names; a file path gives its own name), mkdir, addContentToFile
# (create if needed, append), readContentFromFile

# clarify:
# missing parents -> mkdir and addContentToFile create them
# ls / read on a missing path -> not expected (LC), walk would create a directory
# ls on a file -> just its name
# file vs directory name clash -> not expected (LC), not checked

# design:
# path trie
# use a trie of path components and append file contents in chunks


class Node:
    def __init__(self):
        self.children = {}
        self.chunks = []
        self.is_file = False


# T: O(path length + output), plus O(k log k) for ls, S: O(names + content)
class FileSystem:
    def __init__(self):
        self.root = Node()

    def walk(self, path, create=False):
        node = self.root
        for name in path.split("/"):
            if not name:
                continue
            if create and name not in node.children:
                node.children[name] = Node()
            node = node.children[name]
        return node

    def ls(self, path):
        node = self.walk(path)
        if node.is_file:
            return [path.split("/")[-1]]
        return sorted(node.children)

    def mkdir(self, path):
        self.walk(path, True)

    def addContentToFile(self, path, content):
        node = self.walk(path, True)
        node.is_file = True
        node.chunks.append(content)

    def readContentFromFile(self, path):
        return "".join(self.walk(path).chunks)


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    fs = FileSystem()
    fs.mkdir("/x/y")
    fs.addContentToFile("/x/y/a", "hi")
    fs.addContentToFile("/x/y/a", "!")
    test("directory", fs.ls('/x/y'), ['a'])
    test("contents", fs.readContentFromFile('/x/y/a'), 'hi!')
    test("file", fs.ls("/x/y/a"), ["a"])
    test("root", fs.ls("/"), ["x"])


main()


# follow-up:
# 1. fast ls -> cache sorted names and invalidate on insert
# 2. rename -> move a subtree between parent dictionaries
