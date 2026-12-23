class Solution:
    # Time: O(n * m * w) for n patterns of length up to m and a word of length w
    # Space: O(1)
    def num_of_strings(self, patterns: list[str], word: str) -> int:
        return sum(pattern in word for pattern in patterns)
