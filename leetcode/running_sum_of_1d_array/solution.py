from itertools import accumulate


class Solution:
    # Time: O(n)
    # Space: O(n) for the output
    def running_sum(self, nums: list[int]) -> list[int]:
        return list(accumulate(nums))
