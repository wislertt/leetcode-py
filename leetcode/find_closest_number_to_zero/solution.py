class Solution:
    # Time: O(n)
    # Space: O(1)
    def find_closest_number(self, nums: list[int]) -> int:
        return min(nums, key=lambda x: (abs(x), -x))
