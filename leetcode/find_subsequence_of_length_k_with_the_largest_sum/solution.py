import heapq


class Solution:
    # Time: O(n log k)
    # Space: O(k)
    def max_subsequence(self, nums: list[int], k: int) -> list[int]:
        largest = heapq.nlargest(k, range(len(nums)), key=nums.__getitem__)
        return [nums[i] for i in sorted(largest)]
