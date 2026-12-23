from collections import Counter


class Solution:
    # Time: O(n)
    # Space: O(n)
    def count_k_difference(self, nums: list[int], k: int) -> int:
        seen: Counter[int] = Counter()
        pairs = 0
        for num in nums:
            pairs += seen[num - k] + seen[num + k]
            seen[num] += 1
        return pairs
