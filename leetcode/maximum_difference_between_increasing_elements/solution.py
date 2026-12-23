class Solution:
    # Time: O(n)
    # Space: O(1)
    def maximum_difference(self, nums: list[int]) -> int:
        smallest = nums[0]
        best = -1
        for num in nums:
            if num > smallest:
                best = max(best, num - smallest)
            else:
                smallest = num
        return best
