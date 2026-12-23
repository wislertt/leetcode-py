class Solution:
    # Time: O(n)
    # Space: O(1)
    def min_time_to_type(self, word: str) -> int:
        total = len(word)
        pointer = ord("a")
        for char in word:
            distance = abs(ord(char) - pointer)
            total += min(distance, 26 - distance)
            pointer = ord(char)
        return total
