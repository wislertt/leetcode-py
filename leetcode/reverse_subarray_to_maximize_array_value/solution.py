from itertools import pairwise


class Solution:
    # Time: O(n)
    # Space: O(1)
    def max_value_after_reverse(self, nums: list[int]) -> int:
        first, last = nums[0], nums[-1]
        total = 0
        end_gain = 0
        # Largest lower end and smallest upper end over all adjacent pairs
        max_low = min(nums[0], nums[1])
        min_high = max(nums[0], nums[1])
        for a, b in pairwise(nums):
            edge = abs(a - b)
            total += edge
            # Reversing a prefix or a suffix changes only one edge
            end_gain = max(end_gain, abs(first - b) - edge, abs(last - a) - edge)
            max_low = max(max_low, min(a, b))
            min_high = min(min_high, max(a, b))
        return total + max(end_gain, 2 * (max_low - min_high))
