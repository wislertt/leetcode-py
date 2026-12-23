from collections import Counter


class Solution:
    # Time: O(n), as the values span a fixed range
    # Space: O(1)
    def largest_sum_after_k_negations(self, nums: list[int], k: int) -> int:
        count = Counter(nums)
        total = sum(nums)

        for value in range(-100, 0):
            flips = min(k, count[value])
            total -= 2 * value * flips
            k -= flips

        # Flips left over cancel in pairs, so an odd one costs the smallest absolute value
        if k % 2:
            total -= 2 * min(abs(num) for num in nums)

        return total
