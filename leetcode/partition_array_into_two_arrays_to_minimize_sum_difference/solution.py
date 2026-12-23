from bisect import bisect_left


class Solution:
    # Meet in the middle, with n = len(nums) // 2
    # Time: O(n * 2^n)
    # Space: O(2^n)
    def minimum_difference(self, nums: list[int]) -> int:
        n = len(nums) // 2
        total = sum(nums)
        left = self._sums_by_size(nums[:n])
        right = self._sums_by_size(nums[n:])
        best = abs(total - 2 * sum(nums[:n]))

        for size, left_sums in enumerate(left):
            right_sums = sorted(right[n - size])
            for left_sum in left_sums:
                # the ideal right sum brings the picked sum to half of the total
                index = bisect_left(right_sums, total // 2 - left_sum)
                for right_sum in right_sums[max(index - 1, 0) : index + 2]:
                    best = min(best, abs(total - 2 * (left_sum + right_sum)))
        return best

    def _sums_by_size(self, values: list[int]) -> list[list[int]]:
        groups: list[list[int]] = [[0]]
        for value in values:
            groups.append([])
            for size in range(len(groups) - 1, 0, -1):
                groups[size].extend([partial + value for partial in groups[size - 1]])
        return groups
