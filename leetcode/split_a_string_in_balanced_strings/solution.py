class Solution:
    # Time: O(n)
    # Space: O(1)
    def balanced_string_split(self, s: str) -> int:
        pieces = 0
        balance = 0
        for ch in s:
            balance += 1 if ch == "L" else -1
            if balance == 0:
                pieces += 1
        return pieces
