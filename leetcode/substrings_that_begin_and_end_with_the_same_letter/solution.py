class Solution:
    # Time: O(n)
    # Space: O(1), at most 26 counters
    def number_of_substrings(self, s: str) -> int:
        counts: dict[str, int] = {}
        total = 0
        for char in s:
            counts[char] = counts.get(char, 0) + 1
            total += counts[char]
        return total
