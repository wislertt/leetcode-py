import heapq


class MovieRentingSystem:
    # Time: O(m), m = len(entries)
    # Space: O(m)
    def __init__(self, n: int, entries: list[list[int]]) -> None:
        del n
        self.price: dict[tuple[int, int], int] = {}
        self.rented: set[tuple[int, int]] = set()
        self.free_heaps: dict[int, list[tuple[int, int]]] = {}
        self.rented_heap: list[tuple[int, int, int]] = []
        for shop, movie, price in entries:
            self.price[shop, movie] = price
            self.free_heaps.setdefault(movie, []).append((price, shop))
        for heap in self.free_heaps.values():
            heapq.heapify(heap)

    # Time: O(log(m + q)) amortized, q = number of calls
    # Space: O(1)
    def search(self, movie: int) -> list[int]:
        heap = self.free_heaps.get(movie, [])
        top: list[tuple[int, int]] = []
        while heap and len(top) < 5:
            entry = heapq.heappop(heap)
            # Stale and duplicate entries are dropped here, so each is paid for once
            if (entry[1], movie) not in self.rented and (not top or top[-1] != entry):
                top.append(entry)
        for entry in top:
            heapq.heappush(heap, entry)
        return [shop for _, shop in top]

    # Time: O(log(m + q)), q = number of calls
    # Space: O(1) per call, O(m + q) held in the heaps and set
    def rent(self, shop: int, movie: int) -> None:
        self.rented.add((shop, movie))
        heapq.heappush(self.rented_heap, (self.price[shop, movie], shop, movie))

    # Time: O(log(m + q)), q = number of calls
    # Space: O(1) per call, O(m + q) held in the heaps
    def drop(self, shop: int, movie: int) -> None:
        self.rented.remove((shop, movie))
        heapq.heappush(self.free_heaps[movie], (self.price[shop, movie], shop))

    # Time: O(log(m + q)) amortized, q = number of calls
    # Space: O(1)
    def report(self) -> list[list[int]]:
        top: list[tuple[int, int, int]] = []
        while self.rented_heap and len(top) < 5:
            entry = heapq.heappop(self.rented_heap)
            if (entry[1], entry[2]) in self.rented and (not top or top[-1] != entry):
                top.append(entry)
        for entry in top:
            heapq.heappush(self.rented_heap, entry)
        return [[shop, movie] for _, shop, movie in top]
