# 09 · Stock Price Fluctuation (Cisco Meraki phone, Medium) — LC 2034
# An update replaces the price at its timestamp. Current is the latest timestamp's
# price. Minimum and maximum use the latest price at every timestamp.
#
# clarify:
# timestamps and prices are positive; queries follow at least one update
# updates can arrive out of order and different timestamps may share a price
# correcting the latest timestamp changes the current price

from heapq import heappop, heappush


# core idea: each heap stores price/timestamp pairs; discard a top after it goes stale
# T: O(log U) per update, O(1) current, O(log U) amortized per op; S: O(U) updates
class StockPrice:
    def __init__(self):
        self.price_at = {}
        self.latest = 0
        self.min_heap = []
        self.max_heap = []

    def update(self, timestamp, price):
        self.price_at[timestamp] = price
        self.latest = max(self.latest, timestamp)
        heappush(self.min_heap, (price, timestamp))
        heappush(self.max_heap, (-price, timestamp))

    def current(self):
        return self.price_at[self.latest]

    def maximum(self):
        while True:
            neg_price, timestamp = self.max_heap[0]
            if self.price_at[timestamp] == -neg_price:
                return -neg_price
            heappop(self.max_heap)

    def minimum(self):
        while True:
            price, timestamp = self.min_heap[0]
            if self.price_at[timestamp] == price:
                return price
            heappop(self.min_heap)


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    stock = StockPrice()
    stock.update(2, 5)
    stock.update(1, 10)
    test("out-of-order-current", stock.current(), 5)
    stock.update(1, 3)
    test("discard-old-max", stock.maximum(), 5)
    stock.update(1, 9)
    test("discard-old-min", stock.minimum(), 5)
    stock.update(2, 7)
    test("correct-latest", stock.current(), 7)
    stock.update(1, 7)
    stock.update(1, 9)
    test("same-price-at-two-times", stock.minimum(), 7)
    test("corrected-maximum", stock.maximum(), 9)


main()

# follow-up:
# 1. bound heap size by live timestamps -> rebuild both heaps when stale entries pile up
# 2. price range over a time window -> ordered timestamps + segment tree over prices
# 3. sorted multiset -> erase one old price per correction, query either end
# 4. concurrent readers and writers -> hold one lock across the dict and both heaps
