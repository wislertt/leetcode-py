class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def sort_even_odd(self, nums: list[int]) -> list[int]:
        result = nums.copy()
        result[::2] = sorted(nums[::2])
        result[1::2] = sorted(nums[1::2], reverse=True)
        return result
