import heapq


class Solution:
    # Time: O(n + k log n)
    # Space: O(n)
    def maximum_product(self, nums: list[int], k: int) -> int:
        heap = list(nums)
        heapq.heapify(heap)
        for _ in range(k):
            heapq.heapreplace(heap, heap[0] + 1)

        mod = 1_000_000_007
        product = 1
        for value in heap:
            product = product * value % mod
        return product
