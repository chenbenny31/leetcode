# 15 · Design Circular Queue (Cloudflare phone screens 2024, 2025-03, 2025-12) — LC 622
# fixed capacity k; en_queue / de_queue return False when full / empty;
# front / rear return -1 when empty; is_empty, is_full. The reports say "LC 622 with a
# change" without naming it; the follow-ups list the likely ones. Thread-safe: must/01
#
# clarify:
# k >= 1 -> % k is safe
# values >= 0 -> -1 is a safe "empty" answer
# full -> reject the new value; overwrite the oldest is a follow-up


# core idea: fixed list + head idx + count; the tail slot is (head + count) % k;
# count tells full from empty
# T: O(1) per op, S: O(k)
class MyCircularQueue:
    def __init__(self, k):
        # circular storage, len k
        self.data = [0] * k
        # idx of the front element
        self.head = 0
        # num of stored elements
        self.count = 0

    def en_queue(self, value):
        if self.is_full():
            return False
        # first free slot after the last element
        tail = (self.head + self.count) % len(self.data)
        self.data[tail] = value
        self.count += 1
        return True

    def de_queue(self):
        if self.is_empty():
            return False
        self.head = (self.head + 1) % len(self.data)
        self.count -= 1
        return True

    def front(self):
        if self.is_empty():
            return -1
        return self.data[self.head]

    def rear(self):
        if self.is_empty():
            return -1
        last = (self.head + self.count - 1) % len(self.data)
        return self.data[last]

    def is_empty(self):
        return self.count == 0

    def is_full(self):
        return self.count == len(self.data)


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    q = MyCircularQueue(2)
    test("empty-front", q.front(), -1)
    test("empty-rear", q.rear(), -1)
    test("empty-dequeue", q.de_queue(), False)
    test("enqueue", q.en_queue(1), True)
    q.en_queue(2)
    test("full", q.is_full(), True)
    test("reject-when-full", q.en_queue(3), False)
    q.de_queue()
    q.en_queue(3)
    test("wrap-front", q.front(), 2)
    test("wrap-rear", q.rear(), 3)
    q.de_queue()
    q.de_queue()
    test("empty-again", q.is_empty(), True)


main()

# follow-up:
# 1. overwrite the oldest when full (last k samples) -> write at tail, move head forward
# 2. average of the last k values (RTT window) -> running sum; subtract on overwrite
# 3. thread-safe -> one lock around every method (must/01)
# 4. blocking put / get -> one lock + conditions not_full / not_empty
# 5. no count field -> one slot unused: empty = head == tail, full = next(tail) == head
# 6. grow when full -> new list of 2k, copy in order from head, head = 0
# 7. deque (LC 641) -> insert_front: head = (head - 1) % k, then write at head
