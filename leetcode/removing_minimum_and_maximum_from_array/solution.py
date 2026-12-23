class Solution:
    # Time: O(n)
    # Space: O(1)
    def minimum_deletions(self, nums: list[int]) -> int:
        n = len(nums)
        low = high = 0
        for index, value in enumerate(nums):
            if value < nums[low]:
                low = index
            if value > nums[high]:
                high = index
        first, last = sorted((low, high))
        return min(last + 1, n - first, first + 1 + n - last)
