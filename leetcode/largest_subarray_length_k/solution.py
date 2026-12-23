class Solution:
    # Time: O(n)
    # Space: O(k) for the returned slice
    def largest_subarray(self, nums: list[int], k: int) -> list[int]:
        # Values are distinct, so the largest first element decides the winner.
        start = max(range(len(nums) - k + 1), key=nums.__getitem__)
        return nums[start : start + k]
