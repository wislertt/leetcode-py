from collections import Counter


class Solution:
    # Time: O(n)
    # Space: O(n)
    def find_lonely(self, nums: list[int]) -> list[int]:
        counts = Counter(nums)
        return [
            x
            for x, count in counts.items()
            if count == 1 and x - 1 not in counts and x + 1 not in counts
        ]
