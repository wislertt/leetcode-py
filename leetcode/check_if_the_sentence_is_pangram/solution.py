class Solution:
    # Time: O(n)
    # Space: O(1), the set holds at most 26 letters
    def check_if_pangram(self, sentence: str) -> bool:
        return len(set(sentence)) == 26
