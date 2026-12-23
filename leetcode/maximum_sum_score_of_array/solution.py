class Solution:
    # Time: O(n)
    # Space: O(1)
    def maximum_sum_score(self, nums: list[int]) -> int:
        prefix, suffix = 0, sum(nums)
        best = max(nums[0], suffix)
        for num in nums:
            prefix += num
            best = max(best, prefix, suffix)
            suffix -= num
        return best
