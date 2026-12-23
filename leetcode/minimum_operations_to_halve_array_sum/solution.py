import heapq


class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def halve_array(self, nums: list[int]) -> int:
        # No value is halved more than 20 times, so this scale keeps every half an integer
        heap = [-(num << 20) for num in nums]
        heapq.heapify(heap)
        remaining = sum(nums) << 19
        operations = 0
        while remaining > 0:
            half = -heap[0] >> 1
            heapq.heapreplace(heap, -half)
            remaining -= half
            operations += 1
        return operations
