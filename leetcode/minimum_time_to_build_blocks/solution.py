import heapq


class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def min_build_time(self, blocks: list[int], split: int) -> int:
        # In reverse, a split merges two blocks into one that takes split + max(a, b).
        heap = blocks.copy()
        heapq.heapify(heap)
        while len(heap) > 1:
            heapq.heappop(heap)
            heapq.heapreplace(heap, heap[0] + split)
        return heap[0]
