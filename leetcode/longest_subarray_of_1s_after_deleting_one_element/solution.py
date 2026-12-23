class Solution:
    # Time: O(n)
    # Space: O(1)
    def longest_subarray(self, nums: list[int]) -> int:
        # Window holds at most one zero, and that zero is the deleted element
        left = zeros = best = 0
        for right, num in enumerate(nums):
            zeros += num == 0
            while zeros > 1:
                zeros -= nums[left] == 0
                left += 1
            best = max(best, right - left)
        return best
