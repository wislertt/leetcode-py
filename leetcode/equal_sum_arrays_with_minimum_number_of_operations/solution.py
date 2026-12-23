class Solution:
    # Time: O(n + m)
    # Space: O(1)
    def min_operations(self, nums1: list[int], nums2: list[int]) -> int:
        diff = sum(nums1) - sum(nums2)
        if diff < 0:
            nums1, nums2, diff = nums2, nums1, -diff

        # gains[g] counts the elements that can close the gap by at most g
        gains = [0] * 6
        for num in nums1:
            gains[num - 1] += 1
        for num in nums2:
            gains[6 - num] += 1

        operations = 0
        for gain in range(5, 0, -1):
            used = min(gains[gain], (diff + gain - 1) // gain)
            operations += used
            diff -= used * gain
            if diff <= 0:
                return operations
        return -1
