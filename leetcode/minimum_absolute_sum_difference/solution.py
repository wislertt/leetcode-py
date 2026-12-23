import bisect


class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def min_absolute_sum_diff(self, nums1: list[int], nums2: list[int]) -> int:
        ordered = sorted(nums1)
        total = 0
        best_gain = 0
        for a, b in zip(nums1, nums2, strict=True):
            diff = abs(a - b)
            total += diff
            i = bisect.bisect_left(ordered, b)
            if i < len(ordered):
                best_gain = max(best_gain, diff - (ordered[i] - b))
            if i > 0:
                best_gain = max(best_gain, diff - (b - ordered[i - 1]))
        return (total - best_gain) % 1_000_000_007
