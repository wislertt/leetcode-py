class Solution:
    # Time: O(n)
    # Space: O(1)
    def smallest_equal(self, nums: list[int]) -> int:
        return next((i for i, v in enumerate(nums) if i % 10 == v), -1)
