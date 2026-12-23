from collections import Counter


class Solution:
    # Time: O(n * d), d = digits per number
    # Space: O(n + d)
    def count_nice_pairs(self, nums: list[int]) -> int:
        mod = 1_000_000_007
        # A pair is nice exactly when both numbers share the same x - rev(x).
        seen: Counter[int] = Counter()
        pairs = 0
        for num in nums:
            key = num - int(str(num)[::-1])
            pairs += seen[key]
            seen[key] += 1
        return pairs % mod
