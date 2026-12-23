class Solution:
    # Time: O(n log n) for n = len(text): lowering, splitting, stable sort by length, joining
    # Space: O(n)
    def arrange_words(self, text: str) -> str:
        words = text.lower().split(" ")
        words.sort(key=len)
        return " ".join(words).capitalize()
