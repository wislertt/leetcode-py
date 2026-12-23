class Solution:
    # Time: O(n), n = len(text): split, count, join and padding are each linear
    # Space: O(n)
    def reorder_spaces(self, text: str) -> str:
        words = text.split()
        spaces = text.count(" ")
        gap, extra = divmod(spaces, len(words) - 1) if len(words) > 1 else (0, spaces)
        return (" " * gap).join(words) + " " * extra
