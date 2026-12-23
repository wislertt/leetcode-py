from bisect import bisect_right


class Solution:
    # Time: O((q + w) * L + (q + w) * log(w)), with L the longest string
    # Space: O(w)
    def num_smaller_by_frequency(self, queries: list[str], words: list[str]) -> list[int]:
        def smallest_frequency(s: str) -> int:
            return s.count(min(s))

        frequencies = sorted(smallest_frequency(word) for word in words)
        return [
            len(frequencies) - bisect_right(frequencies, smallest_frequency(query))
            for query in queries
        ]
