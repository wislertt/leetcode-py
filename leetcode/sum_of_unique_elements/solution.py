from collections import Counter


class Solution:
    # Time: O(n)
    # Space: O(n)
    def sum_of_unique(self, nums: list[int]) -> int:
        return sum(value for value, count in Counter(nums).items() if count == 1)
