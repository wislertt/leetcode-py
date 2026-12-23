class Solution:
    # Time: O(n)
    # Space: O(n)
    def capitalize_title(self, title: str) -> str:
        words = title.split(" ")
        return " ".join(w.lower() if len(w) <= 2 else w.capitalize() for w in words)
