class Solution:
    # Time: O(n)
    # Space: O(1), at most 45 distinct dominoes
    def num_equiv_domino_pairs(self, dominoes: list[list[int]]) -> int:
        counts: dict[tuple[int, int], int] = {}
        pairs = 0
        for a, b in dominoes:
            key = (min(a, b), max(a, b))
            seen = counts.get(key, 0)
            pairs += seen
            counts[key] = seen + 1
        return pairs
