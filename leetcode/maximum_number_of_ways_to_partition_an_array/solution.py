from collections import Counter
from itertools import accumulate


class Solution:
    # Time: O(n)
    # Space: O(n)
    def ways_to_partition(self, nums: list[int], k: int) -> int:
        total = sum(nums)
        # balance = left sum minus right sum, for the pivot right after each index
        balances = [2 * prefix - total for prefix in accumulate(nums)]
        right = Counter(balances[:-1])  # pivots at or after the current index
        left: Counter[int] = Counter()  # pivots before it
        best = right[0]
        for num, balance in zip(nums, balances, strict=True):
            delta = k - num
            best = max(best, left[delta] + right[-delta])
            left[balance] += 1
            right[balance] -= 1
        return best
