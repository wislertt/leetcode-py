class Solution:
    # Time: O(n)
    # Space: O(n)
    def find_ocurrences(self, text: str, first: str, second: str) -> list[str]:
        words = text.split()
        return [
            third
            for a, b, third in zip(words, words[1:], words[2:], strict=False)
            if a == first and b == second
        ]
