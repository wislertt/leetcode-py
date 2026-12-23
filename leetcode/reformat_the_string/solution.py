class Solution:
    # Time: O(n)
    # Space: O(n)
    def reformat(self, s: str) -> str:
        letters = [c for c in s if c.isalpha()]
        digits = [c for c in s if c.isdigit()]
        if abs(len(letters) - len(digits)) > 1:
            return ""
        longer, shorter = (letters, digits) if len(letters) >= len(digits) else (digits, letters)
        result = [""] * len(s)
        result[::2] = longer
        result[1::2] = shorter
        return "".join(result)
