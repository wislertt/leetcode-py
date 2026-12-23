class Solution:
    # Time: O(n * 2^(n/2))
    # Space: O(2^(n/2) + n)
    def min_abs_difference(self, nums: list[int], goal: int) -> int:
        half = len(nums) // 2
        left = self._subset_sums(nums[:half])
        right = self._subset_sums(nums[half:])

        best = abs(goal)
        i, j = 0, len(right) - 1
        while i < len(left) and j >= 0:
            diff = left[i] + right[j] - goal
            best = min(best, abs(diff))
            if diff < 0:
                i += 1
            elif diff > 0:
                j -= 1
            else:
                break
        return best

    def _subset_sums(self, values: list[int]) -> list[int]:
        sums = {0}
        for value in values:
            sums |= {total + value for total in sums}
        return sorted(sums)
