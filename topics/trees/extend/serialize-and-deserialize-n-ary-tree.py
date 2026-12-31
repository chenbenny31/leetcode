# problem:
# LC 428 Serialize and Deserialize N-ary Tree
# Encode a tree and restore its values and child order

# clarify:
# children -> ordered lists

# design:
# preorder of "val,num of children", no null markers


class NaryNode:
    def __init__(self, val, children=None):
        self.val = val
        self.children = []
        if children:
            self.children = children


# T: O(n), S: O(n)
class NaryCodec:
    def serialize(self, root):
        tokens = []

        def write(node):
            tokens.append(str(node.val))
            tokens.append(str(len(node.children)))
            for child in node.children:
                write(child)

        if root:
            write(root)
        return ",".join(tokens)

    def deserialize(self, data):
        if data == "":
            return None
        tokens = data.split(",")
        pos = 0

        def dfs():
            nonlocal pos
            node = NaryNode(int(tokens[pos]))
            num_children = int(tokens[pos + 1])
            pos += 2
            for _ in range(num_children):
                node.children.append(dfs())
            return node

        return dfs()


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    c = NaryCodec()
    r = NaryNode(3, [NaryNode(4)])
    test("round-trip", c.deserialize(c.serialize(r)).children[0].val, 4)
    test("empty", c.deserialize(c.serialize(None)), None)


main()


# follow-up:
# 1. binary tree -> use null markers for missing children
# 2. related problem -> trees/must/serialize-tree.py
