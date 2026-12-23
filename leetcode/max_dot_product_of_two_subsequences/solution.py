class Solution:
    # Time: O(m * n)
    # Space: O(n)
    def max_dot_product(self, nums1: list[int], nums2: list[int]) -> int:
        # Below any reachable product sum, so it never wins a max
        unset = -(10**9)
        prev = [unset] * (len(nums2) + 1)
        for a in nums1:
            curr = [unset] * (len(nums2) + 1)
            for j, b in enumerate(nums2, 1):
                curr[j] = max(a * b + max(prev[j - 1], 0), prev[j], curr[j - 1])
            prev = curr
        return prev[-1]
