class Solution:
    # Time: O(n)
    # Space: O(n)
    def remove_vowels(self, s: str) -> str:
        return "".join(char for char in s if char not in "aeiou")
