import itertools


class Solution:
    # Time: O(n log n + m) for n numbers and m requests
    # Space: O(n)
    def max_sum_range_query(self, nums: list[int], requests: list[list[int]]) -> int:
        mod = 1_000_000_007
        diff = [0] * (len(nums) + 1)
        for start, end in requests:
            diff[start] += 1
            diff[end + 1] -= 1

        counts = sorted(itertools.accumulate(diff[:-1]))
        return sum(c * x for c, x in zip(counts, sorted(nums), strict=True)) % mod
