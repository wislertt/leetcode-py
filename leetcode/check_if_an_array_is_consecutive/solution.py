class Solution:
    # Time: O(n)
    # Space: O(n)
    def is_consecutive(self, nums: list[int]) -> bool:
        return max(nums) - min(nums) + 1 == len(nums) == len(set(nums))
