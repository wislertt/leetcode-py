class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def minimum_removal(self, beans: list[int]) -> int:
        ordered = sorted(beans)
        size = len(ordered)
        kept = max(count * (size - i) for i, count in enumerate(ordered))
        return sum(ordered) - kept
