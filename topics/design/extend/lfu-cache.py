# problem:
# LC 460 LFU Cache (Hard)
# get(key) returns the value or -1; put(key, value) inserts or updates; when full, evict
# the least frequently used key, ties -> least recently used; both O(1) average

# clarify:
# what counts as a use -> get and put both
# put on an existing key -> update the value, cnt a use
# capacity 0 -> put is a no-op

# design:
# a list per frequency + min_freq
# one recency list per freq + the smallest freq in use; a use moves the node to the
# front of the next freq's list; evict the back of the min freq's list


from collections import OrderedDict


class Node:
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
        self.head = Node(0, 0)
        self.tail = Node(0, 0)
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


# T: O(1) average per op, S: O(capacity)
class LFUCache:
    def __init__(self, capacity):
        # max items kept
        self.cap = capacity
        # smallest freq with a non-empty list
        self.min_freq = 0
        # nodes[key] = its node (value, freq, place in its freq's list)
        self.nodes = {}
        # lists[f] = DList of the nodes used f times
        self.lists = {}

    def add_to(self, freq, node):
        if freq not in self.lists:
            self.lists[freq] = DList()
        self.lists[freq].push_front(node)

    # move node from its freq list to the front of the freq + 1 list
    def touch(self, node):
        old = self.lists[node.freq]
        old.remove(node)
        if node.freq == self.min_freq and old.size == 0:
            self.min_freq += 1
        node.freq += 1
        self.add_to(node.freq, node)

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
            # least recent node in the least frequent list
            victim = self.lists[self.min_freq].pop_back()
            del self.nodes[victim.key]
        node = Node(key, value)
        self.nodes[key] = node
        self.add_to(1, node)
        # a new key is always the least frequent
        self.min_freq = 1


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    cache = LFUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    cache.put(3, 3)
    test("evicted", cache.get(1), -1)
    test("kept", cache.get(2), 2)
    cache.put(4, 4)
    test("lower-frequency", cache.get(3), -1)
    cache.put(2, 20)
    test("updated", cache.get(2), 20)
    empty = LFUCache(0)
    empty.put(1, 2)
    test("zero-capacity", empty.get(1), -1)
    single = LFUCache(1)
    single.put(1, 2)
    test("single", single.get(1), 2)


main()


# ==================== follow-up 3 ====================
# OrderedDict allowed -> lists[f] = OrderedDict of keys; popitem(last=False) evicts

class OrderedLFU:
    def __init__(self, capacity):
        self.cap = capacity
        self.min_freq = 0
        self.vals = {}
        self.freq = {}
        # lists[f] = keys used f times, least recent first
        self.lists = {}

    def add_to(self, freq, key):
        if freq not in self.lists:
            self.lists[freq] = OrderedDict()
        self.lists[freq][key] = True

    def touch(self, key):
        cnt = self.freq[key]
        del self.lists[cnt][key]
        if cnt == self.min_freq and not self.lists[cnt]:
            self.min_freq += 1
        self.freq[key] = cnt + 1
        self.add_to(cnt + 1, key)

    def get(self, key):
        if key not in self.vals:
            return -1
        self.touch(key)
        return self.vals[key]

    def put(self, key, value):
        if self.cap == 0:
            return
        if key in self.vals:
            self.vals[key] = value
            self.touch(key)
            return
        if len(self.vals) == self.cap:
            victim, _ = self.lists[self.min_freq].popitem(last=False)
            del self.vals[victim]
            del self.freq[victim]
        self.vals[key] = value
        self.freq[key] = 1
        self.add_to(1, key)
        self.min_freq = 1

# follow-up:
# 1. why not a heap of (freq, time) -> O(log n) per op plus stale entries
# 2. LRU (LC 146) -> the same thing with a single list: lru-cache
