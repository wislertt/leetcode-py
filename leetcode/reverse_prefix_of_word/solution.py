class Solution:
    # Time: O(n)
    # Space: O(n)
    def reverse_prefix(self, word: str, ch: str) -> str:
        end = word.find(ch) + 1
        return word[:end][::-1] + word[end:]
