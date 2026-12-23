class Solution:
    # Time: O(n)
    # Space: O(n)
    def modify_string(self, s: str) -> str:
        chars = list(s)
        for i, char in enumerate(chars):
            if char == "?":
                # Two neighbors can block at most two of the three letters
                neighbors = chars[max(i - 1, 0) : i + 2]
                chars[i] = next(letter for letter in "abc" if letter not in neighbors)
        return "".join(chars)
