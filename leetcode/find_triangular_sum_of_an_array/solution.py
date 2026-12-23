import math


class Solution:
    # Time: O(n log n)
    # Space: O(1)
    def triangular_sum(self, nums: list[int]) -> int:
        # nums[i] contributes C(n-1, i) times: take it mod 2 and mod 5 by Lucas, then CRT
        row = len(nums) - 1
        total = 0
        for i, num in enumerate(nums):
            mod_two = int(i & row == i)
            mod_five = 1
            top, bottom = row, i
            while bottom and mod_five:
                mod_five = mod_five * math.comb(top % 5, bottom % 5) % 5
                top //= 5
                bottom //= 5
            total += (5 * mod_two + 6 * mod_five) * num
        return total % 10
