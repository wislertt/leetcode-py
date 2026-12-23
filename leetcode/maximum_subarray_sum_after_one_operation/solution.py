class Solution:
    # Time: O(n)
    # Space: O(1)
    def max_sum_after_operation(self, nums: list[int]) -> int:
        # best sums of a subarray ending here, without and with the square already used
        unused = 0
        used = 0
        best = 0
        for x in nums:
            prefix = max(unused, 0)
            used = max(prefix + x * x, used + x)
            unused = prefix + x
            best = max(best, used)
        return best
