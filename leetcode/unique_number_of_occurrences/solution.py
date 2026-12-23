from collections import Counter


class Solution:
    # Time: O(n)
    # Space: O(n)
    def unique_occurrences(self, arr: list[int]) -> bool:
        counts = Counter(arr).values()
        return len(set(counts)) == len(counts)
