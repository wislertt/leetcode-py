class Solution:
    # Time: O(n)
    # Space: O(1)
    def maximum_alternating_subarray_sum(self, nums: list[int]) -> int:
        best = plus = nums[0]
        minus = 0  # no subtracted term yet, and max(0, 0) starts fresh
        for i in range(1, len(nums)):
            x = nums[i]
            # plus and minus: best subarray ending here whose last term is added or subtracted
            plus, minus = max(minus, 0) + x, plus - x
            best = max(best, plus, minus)
        return best
