class Solution:
    # Time: O(n)
    # Space: O(n)
    def sort_sentence(self, s: str) -> str:
        words = s.split()
        ordered = [""] * len(words)
        for word in words:
            ordered[int(word[-1]) - 1] = word[:-1]
        return " ".join(ordered)
