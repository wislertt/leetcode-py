class Solution:
    # Time: O(n)
    # Space: O(1)
    def count_elements(self, nums: list[int]) -> int:
        low, high = min(nums), max(nums)
        return sum(low < num < high for num in nums)
