import heapq


class Solution:
    # Time: O(n + k log n)
    # Space: O(n)
    def min_stone_sum(self, piles: list[int], k: int) -> int:
        heap = [-pile for pile in piles]
        heapq.heapify(heap)
        for _ in range(k):
            # Floor division of the negated size keeps the rounded-up half
            heapq.heapreplace(heap, heap[0] // 2)
        return -sum(heap)
