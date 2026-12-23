class Solution:
    # Time: O(n)
    # Space: O(1)
    def min_operations(self, nums: list[int]) -> int:
        previous = 0
        operations = 0
        for num in nums:
            previous = max(num, previous + 1)
            operations += previous - num
        return operations
