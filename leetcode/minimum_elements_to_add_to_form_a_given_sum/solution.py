class Solution:
    # Time: O(n)
    # Space: O(1)
    def min_elements(self, nums: list[int], limit: int, goal: int) -> int:
        return (abs(goal - sum(nums)) + limit - 1) // limit
