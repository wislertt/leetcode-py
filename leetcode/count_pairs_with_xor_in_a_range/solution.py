from collections import Counter


class Solution:
    # Time: O(n log m), m = max(max(nums), high)
    # Space: O(n)
    def count_pairs(self, nums: list[int], low: int, high: int) -> int:
        prefixes = Counter(nums)
        upper, lower = high + 1, low
        ordered_pairs = 0
        # prefixes, upper and lower drop one low bit per round
        while upper:
            if upper & 1:
                ordered_pairs += sum(c * prefixes[p ^ (upper - 1)] for p, c in prefixes.items())
            if lower & 1:
                ordered_pairs -= sum(c * prefixes[p ^ (lower - 1)] for p, c in prefixes.items())
            halved: Counter[int] = Counter()
            for p, c in prefixes.items():
                halved[p >> 1] += c
            prefixes = halved
            upper >>= 1
            lower >>= 1
        return ordered_pairs // 2
