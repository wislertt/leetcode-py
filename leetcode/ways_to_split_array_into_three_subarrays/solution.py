import itertools


class Solution:
    # Time: O(n)
    # Space: O(n)
    def ways_to_split(self, nums: list[int]) -> int:
        mod = 1_000_000_007
        prefix = list(itertools.accumulate(nums))
        last = len(prefix) - 1
        lo = hi = count = 0
        for i in range(last - 1):
            # mid ends in [lo, hi); both bounds only move right as left grows
            lo = max(lo, i + 1)
            while lo < last and prefix[lo] < 2 * prefix[i]:
                lo += 1
            hi = max(hi, lo)
            while hi < last and 2 * prefix[hi] <= prefix[i] + prefix[last]:
                hi += 1
            count += hi - lo
        return count % mod
