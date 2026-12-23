class Solution:
    # Time: O(n log m), n = len(nums), m = max(nums)
    # Space: O(1)
    def min_operations(self, nums: list[int]) -> int:
        increments = sum(num.bit_count() for num in nums)
        doublings = max(max(nums).bit_length() - 1, 0)
        return increments + doublings
