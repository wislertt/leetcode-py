class Solution:
    # Time: O(n)
    # Space: O(1)
    def halves_are_alike(self, s: str) -> bool:
        vowels = frozenset("aeiouAEIOU")
        half = len(s) // 2
        balance = 0
        for i, char in enumerate(s):
            if char in vowels:
                balance += 1 if i < half else -1
        return balance == 0
