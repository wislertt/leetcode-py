class Solution:
    # Time: O(n) where n = len(s), words are matched in place against s
    # Space: O(1)
    def is_prefix_string(self, s: str, words: list[str]) -> bool:
        matched = 0
        for word in words:
            if not s.startswith(word, matched):
                return False
            matched += len(word)
            if matched == len(s):
                return True
        return False
