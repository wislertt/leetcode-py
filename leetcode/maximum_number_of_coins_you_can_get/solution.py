class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def max_coins(self, piles: list[int]) -> int:
        # Greedy: Bob takes the smallest third, you take every second pile of the rest
        ordered = sorted(piles)
        return sum(ordered[len(ordered) // 3 :: 2])
