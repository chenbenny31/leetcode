# 14 · LFU Cache (Cisco ThousandEyes phone 2026-05, Hard) — LC 460, read only
# get returns a value or -1. Put inserts or updates and evicts LFU when full.
# Break frequency ties by least recent use. Both get and updating put count as uses.
#
# clarify:
# new keys start at frequency 1
# capacity 0 -> put is a no-op


class LFUNode:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        # num of uses so far
        self.freq = 1
        self.prev = None
        self.next = None


# doubly linked list with two sentinels: front = most recent, back = least recent
class DList:
    def __init__(self):
        self.head = LFUNode(0, 0)
        self.tail = LFUNode(0, 0)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.size = 0

    def push_front(self, node):
        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node
        self.size += 1

    def remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev
        self.size -= 1

    def pop_back(self):
        node = self.tail.prev
        self.remove(node)
        return node


# core idea: one recency list per freq + the smallest freq in use; a use moves the node
# to the front of the next freq's list; evict the back of the min freq's list
# T: O(1) per op, S: O(capacity)
class LFUCache:
    def __init__(self, capacity):
        self.cap = capacity
        # smallest freq that still has a node
        self.min_freq = 0
        # nodes[key] = its node (value, freq, place in its freq's list)
        self.nodes = {}
        # lists[f] = DList of the nodes used f times; no empty lists are kept
        self.lists = {}

    # moves node from its freq's list to the front of the freq + 1 list
    def touch(self, node):
        old = self.lists[node.freq]
        old.remove(node)
        if old.size == 0:
            del self.lists[node.freq]
            if self.min_freq == node.freq:
                self.min_freq += 1
        node.freq += 1
        if node.freq not in self.lists:
            self.lists[node.freq] = DList()
        self.lists[node.freq].push_front(node)

    def get(self, key):
        if key not in self.nodes:
            return -1
        node = self.nodes[key]
        self.touch(node)
        return node.val

    def put(self, key, value):
        if self.cap == 0:
            return
        if key in self.nodes:
            node = self.nodes[key]
            node.val = value
            self.touch(node)
            return
        if len(self.nodes) == self.cap:
            lst = self.lists[self.min_freq]
            victim = lst.pop_back()
            if lst.size == 0:
                del self.lists[self.min_freq]
            del self.nodes[victim.key]
        node = LFUNode(key, value)
        self.nodes[key] = node
        if 1 not in self.lists:
            self.lists[1] = DList()
        self.lists[1].push_front(node)
        # a new key is always the least frequent
        self.min_freq = 1


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    cache = LFUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    cache.put(3, 3)
    test("tie-evicts-lru", cache.get(1), -1)
    test("hit-promotes", cache.get(2), 2)
    cache.put(4, 4)
    test("evict-least-freq", cache.get(3), -1)
    cache.put(2, 20)
    test("update", cache.get(2), 20)

    cache = LFUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    cache.put(1, 10)
    cache.put(3, 3)
    test("update-counts-as-use", cache.get(2), -1)

    cache = LFUCache(1)
    cache.put(1, 1)
    cache.get(1)
    cache.put(2, 2)
    test("evict-after-min-freq-rises", cache.get(1), -1)
    test("new-key", cache.get(2), 2)

    cache = LFUCache(0)
    cache.put(1, 1)
    test("zero-capacity", cache.get(1), -1)


main()

# follow-up:
# 1. OrderedDict allowed -> lists[f] = OrderedDict of keys; popitem(last=False) evicts
# 2. LRU (LC 146) -> use one global recency list
