from collections import Counter


class Solution:
    # Time: O(n + m + u * v) for n, m lengths and u, v distinct values
    # Space: O(u + v)
    def num_triplets(self, nums1: list[int], nums2: list[int]) -> int:
        freq1, freq2 = Counter(nums1), Counter(nums2)
        total = 0
        for squares, factors in ((freq1, freq2), (freq2, freq1)):
            for value, count in squares.items():
                total += count * self._count_pairs(value * value, factors)
        return total

    def _count_pairs(self, target: int, factors: Counter[int]) -> int:
        pairs = 0
        for small, small_count in factors.items():
            large, remainder = divmod(target, small)
            if remainder or large < small:
                continue
            if large == small:
                pairs += small_count * (small_count - 1) // 2
            else:
                pairs += small_count * factors[large]
        return pairs
