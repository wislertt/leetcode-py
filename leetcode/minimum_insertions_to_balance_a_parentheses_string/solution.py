class Solution:
    # Time: O(n)
    # Space: O(1)
    def min_insertions(self, s: str) -> int:
        insertions = 0
        needed = 0  # right parentheses still owed to earlier '('
        for char in s:
            if char == "(":
                if needed % 2:
                    insertions += 1
                    needed -= 1
                needed += 2
            elif needed:
                needed -= 1
            else:
                insertions += 1
                needed = 1
        return insertions + needed
