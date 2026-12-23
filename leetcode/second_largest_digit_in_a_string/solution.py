class Solution:
    # Time: O(n)
    # Space: O(1)
    def second_highest(self, s: str) -> int:
        first = second = -1
        for char in s:
            if not char.isdigit():
                continue
            digit = int(char)
            if digit > first:
                first, second = digit, first
            elif second < digit < first:
                second = digit
        return second
