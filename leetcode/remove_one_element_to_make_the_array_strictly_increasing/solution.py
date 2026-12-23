class Solution:
    # Time: O(n)
    # Space: O(1)
    def can_be_increasing(self, nums: list[int]) -> bool:
        removed = False
        previous = 0
        for i, num in enumerate(nums):
            if num > previous:
                previous = num
                continue
            if removed:
                return False
            removed = True
            # Drop the earlier element only if num still exceeds the one before it
            if i == 1 or num > nums[i - 2]:
                previous = num
        return True
