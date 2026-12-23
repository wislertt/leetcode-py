from functools import cache
from itertools import combinations


class Solution:
    # Time: O(n * log(n) + 2^n * (n + C(n - 1, m - 1) * m)), where m = n / k is the subset size
    # Space: O(2^n)
    def minimum_incompatibility(self, nums: list[int], k: int) -> int:
        n = len(nums)
        size = n // k
        values = sorted(nums)

        @cache
        def best(used: int) -> int:
            if used == (1 << n) - 1:
                return 0
            # One free index per distinct value, in increasing value order
            picks: dict[int, int] = {}
            for i, value in enumerate(values):
                if not used & (1 << i):
                    picks.setdefault(value, i)
            if len(picks) < size:
                return -1
            # The smallest free value must open some subset, so it is that subset's minimum
            low, *rest = picks
            result = -1
            for others in combinations(rest, size - 1):
                mask = used | (1 << picks[low])
                for value in others:
                    mask |= 1 << picks[value]
                tail = best(mask)
                if tail == -1:
                    continue
                total = tail + (others[-1] if others else low) - low
                if result == -1 or total < result:
                    result = total
            return result

        return best(0)
