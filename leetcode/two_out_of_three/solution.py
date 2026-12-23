from collections import Counter


class Solution:
    # Time: O(a + b + c) for the three array lengths
    # Space: O(a + b + c)
    def two_out_of_three(self, nums1: list[int], nums2: list[int], nums3: list[int]) -> list[int]:
        counts = Counter([*set(nums1), *set(nums2), *set(nums3)])
        return [value for value, count in counts.items() if count >= 2]
