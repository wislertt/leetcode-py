class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def min_product_sum(self, nums1: list[int], nums2: list[int]) -> int:
        return sum(x * y for x, y in zip(sorted(nums1), sorted(nums2, reverse=True), strict=True))
