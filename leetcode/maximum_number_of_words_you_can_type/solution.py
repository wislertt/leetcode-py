class Solution:
    # Time: O(n + b) for n = len(text), b = len(broken_letters)
    # Space: O(n + b) for the split words and the set of broken letters
    def can_be_typed_words(self, text: str, broken_letters: str) -> int:
        broken = set(broken_letters)
        return sum(broken.isdisjoint(word) for word in text.split())
