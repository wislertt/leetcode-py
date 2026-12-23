class Solution:
    # Time: O(n^2 * (k + 1))
    # Space: O(n^2)
    def min_space_wasted_k_resizing(self, nums: list[int], k: int) -> int:
        n = len(nums)
        # waste[i][j]: space wasted when one size covers nums[i..j]
        waste = [[0] * n for _ in range(n)]
        for i in range(n):
            top = total = 0
            for j in range(i, n):
                top = max(top, nums[j])
                total += nums[j]
                waste[i][j] = top * (j - i + 1) - total

        # best[j]: least waste for the first j + 1 elements with the segments allowed so far
        best = waste[0][:]
        for _ in range(k):
            best = [
                min([best[j], *(best[i - 1] + waste[i][j] for i in range(1, j + 1))])
                for j in range(n)
            ]
        return best[-1]
