class Solution:
    # Time: O(n)
    # Space: O(1)
    def min_start_value(self, nums: list[int]) -> int:
        total = lowest = 0
        for num in nums:
            total += num
            lowest = min(lowest, total)
        return 1 - lowest
