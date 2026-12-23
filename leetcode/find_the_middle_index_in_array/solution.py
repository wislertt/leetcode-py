class Solution:
    # Time: O(n)
    # Space: O(1)
    def find_middle_index(self, nums: list[int]) -> int:
        left = 0
        total = sum(nums)
        for i, num in enumerate(nums):
            if left == total - left - num:
                return i
            left += num
        return -1
