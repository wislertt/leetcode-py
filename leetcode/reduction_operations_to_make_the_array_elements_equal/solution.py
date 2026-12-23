class Solution:
    # Time: O(n + m), m is the largest value in nums
    # Space: O(m)
    def reduction_operations(self, nums: list[int]) -> int:
        counts = [0] * (max(nums) + 1)
        for num in nums:
            counts[num] += 1

        operations = 0
        rank = 0
        for count in counts:
            if count:
                operations += rank * count
                rank += 1
        return operations
