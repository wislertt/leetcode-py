class Solution:
    # Time: O(n)
    # Space: O(1)
    def max_sum_div_three(self, nums: list[int]) -> int:
        # best[r] is the largest subset sum with remainder r, -1 if none exists
        best = [0, -1, -1]
        for num in nums:
            for total in tuple(best):
                if total >= 0:
                    candidate = total + num
                    best[candidate % 3] = max(best[candidate % 3], candidate)
        return best[0]
