from collections import Counter


class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def min_set_size(self, arr: list[int]) -> int:
        removed = 0
        size = 0
        for count in sorted(Counter(arr).values(), reverse=True):
            removed += count
            size += 1
            if removed * 2 >= len(arr):
                break
        return size
