class Solution:
    # Time: O(d), d = number of digits in n
    # Space: O(d)
    def thousand_separator(self, n: int) -> str:
        return f"{n:,}".replace(",", ".")
