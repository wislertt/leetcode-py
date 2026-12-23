class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def trim_mean(self, arr: list[int]) -> float:
        cut = len(arr) // 20
        kept = sorted(arr)[cut : len(arr) - cut]
        return sum(kept) / len(kept)
