class Solution:
    # Time: O(n)
    # Space: O(n)
    def most_visited(self, n: int, rounds: list[int]) -> list[int]:
        # Full laps add one visit to every sector, so only the path from start to end counts
        start, end = rounds[0], rounds[-1]
        if start <= end:
            return list(range(start, end + 1))
        return [*range(1, end + 1), *range(start, n + 1)]
