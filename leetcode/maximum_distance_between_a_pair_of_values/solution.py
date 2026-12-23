class Solution:
    # Time: O(n + m)
    # Space: O(1)
    def max_distance(self, nums1: list[int], nums2: list[int]) -> int:
        i = 0
        best = 0
        for j, value in enumerate(nums2):
            while i < len(nums1) and nums1[i] > value:
                i += 1
            if i == len(nums1):
                break
            best = max(best, j - i)
        return best
