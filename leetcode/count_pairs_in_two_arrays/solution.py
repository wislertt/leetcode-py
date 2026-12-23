class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def count_pairs(self, nums1: list[int], nums2: list[int]) -> int:
        diffs = sorted(a - b for a, b in zip(nums1, nums2, strict=True))
        left, right = 0, len(diffs) - 1
        count = 0
        while left < right:
            if diffs[left] + diffs[right] > 0:
                count += right - left
                right -= 1
            else:
                left += 1
        return count
