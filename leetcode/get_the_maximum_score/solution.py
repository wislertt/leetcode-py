class Solution:
    # Time: O(n + m)
    # Space: O(1)
    def max_sum(self, nums1: list[int], nums2: list[int]) -> int:
        i = j = 0
        sum1 = sum2 = 0
        while i < len(nums1) and j < len(nums2):
            if nums1[i] < nums2[j]:
                sum1 += nums1[i]
                i += 1
            elif nums1[i] > nums2[j]:
                sum2 += nums2[j]
                j += 1
            else:
                sum1 = sum2 = max(sum1, sum2) + nums1[i]
                i += 1
                j += 1
        # at most one of the two tails is non-empty
        sum1 += sum(nums1[i:])
        sum2 += sum(nums2[j:])
        return max(sum1, sum2) % 1_000_000_007
