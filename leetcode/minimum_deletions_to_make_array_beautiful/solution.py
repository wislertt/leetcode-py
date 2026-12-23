class Solution:
    # Time: O(n)
    # Space: O(1)
    def min_deletion(self, nums: list[int]) -> int:
        kept = 0
        first = -1
        for num in nums:
            # an even kept count means num opens a new pair
            if kept % 2 == 0:
                first = num
                kept += 1
            elif num != first:
                kept += 1
        return len(nums) - (kept - kept % 2)
