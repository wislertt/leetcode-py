class Solution:
    # Time: O(n)
    # Space: O(n)
    def make_fancy_string(self, s: str) -> str:
        kept: list[str] = []
        for char in s:
            if len(kept) < 2 or kept[-1] != char or kept[-2] != char:
                kept.append(char)
        return "".join(kept)
