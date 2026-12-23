import heapq


class StockPrice:
    # Time: O(1)
    # Space: O(1)
    def __init__(self) -> None:
        self.prices: dict[int, int] = {}
        self.latest = 0
        self.max_heap: list[tuple[int, int]] = []
        self.min_heap: list[tuple[int, int]] = []

    # Time: O(log n) for n updates so far
    # Space: O(1) added per call, O(n) held
    def update(self, timestamp: int, price: int) -> None:
        self.prices[timestamp] = price
        self.latest = max(self.latest, timestamp)
        heapq.heappush(self.max_heap, (-price, timestamp))
        heapq.heappush(self.min_heap, (price, timestamp))

    # Time: O(1)
    # Space: O(1)
    def current(self) -> int:
        return self.prices[self.latest]

    # Time: O(log n) amortized
    # Space: O(1)
    def maximum(self) -> int:
        while self.prices[self.max_heap[0][1]] != -self.max_heap[0][0]:
            heapq.heappop(self.max_heap)
        return -self.max_heap[0][0]

    # Time: O(log n) amortized
    # Space: O(1)
    def minimum(self) -> int:
        while self.prices[self.min_heap[0][1]] != self.min_heap[0][0]:
            heapq.heappop(self.min_heap)
        return self.min_heap[0][0]
