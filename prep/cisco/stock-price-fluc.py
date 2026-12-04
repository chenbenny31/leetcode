from heapq import heappop, heappush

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
