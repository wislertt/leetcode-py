class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def array_rank_transform(self, arr: list[int]) -> list[int]:
        rank = {value: i for i, value in enumerate(sorted(set(arr)), start=1)}
        return [rank[value] for value in arr]
