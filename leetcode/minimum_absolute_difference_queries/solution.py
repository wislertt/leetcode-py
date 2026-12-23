from bisect import bisect_left


class Solution:
    # Time: O(n + d log d + q * d * log n), d <= 100 distinct values
    # Space: O(n + q) with the positions and the answers
    def min_difference(self, nums: list[int], queries: list[list[int]]) -> list[int]:
        positions: dict[int, list[int]] = {}
        for index, value in enumerate(nums):
            positions.setdefault(value, []).append(index)
        ordered = sorted(positions.items())

        answers: list[int] = []
        for left, right in queries:
            best = -1
            previous = -1
            for value, indices in ordered:
                i = bisect_left(indices, left)
                if i == len(indices) or indices[i] > right:
                    continue
                if previous != -1 and (best == -1 or value - previous < best):
                    best = value - previous
                previous = value
            answers.append(best)
        return answers
