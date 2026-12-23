from math import isqrt


class Solution:
    # Time: O(n * sqrt(m)), n = len(nums), m = max(nums)
    # Space: O(1)
    def sum_four_divisors(self, nums: list[int]) -> int:
        total = 0
        for num in nums:
            root = isqrt(num)
            # A perfect square has an odd number of divisors
            if root * root == num:
                continue
            pairs = 0
            pair_sum = 0
            for divisor in range(1, root + 1):
                if num % divisor == 0:
                    pairs += 1
                    if pairs > 2:
                        break
                    pair_sum += divisor + num // divisor
            if pairs == 2:
                total += pair_sum
        return total
