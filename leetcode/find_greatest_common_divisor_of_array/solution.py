import math


class Solution:
    # Time: O(n + log m), m = max value
    # Space: O(1)
    def find_gcd(self, nums: list[int]) -> int:
        return math.gcd(min(nums), max(nums))
