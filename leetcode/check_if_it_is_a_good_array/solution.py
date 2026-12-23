import math


class Solution:
    # Time: O(n + log(max(nums)))
    # Space: O(1)
    def is_good_array(self, nums: list[int]) -> bool:
        # Bezout's identity: 1 is reachable exactly when the gcd of all numbers is 1.
        divisor = 0
        for num in nums:
            divisor = math.gcd(divisor, num)
            if divisor == 1:
                return True
        return False
