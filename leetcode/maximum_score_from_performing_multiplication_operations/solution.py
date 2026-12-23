class Solution:
    # Time: O(m^2)
    # Space: O(m)
    def maximum_score(self, nums: list[int], multipliers: list[int]) -> int:
        n, m = len(nums), len(multipliers)
        # best[left]: best score from operation i on, after left picks from the start
        best = [0] * (m + 1)
        for i in range(m - 1, -1, -1):
            mult = multipliers[i]
            for left in range(i + 1):
                from_start = mult * nums[left] + best[left + 1]
                from_end = mult * nums[n - 1 - i + left] + best[left]
                best[left] = max(from_start, from_end)
        return best[0]
