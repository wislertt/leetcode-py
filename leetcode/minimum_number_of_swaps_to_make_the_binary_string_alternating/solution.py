class Solution:
    # Time: O(n)
    # Space: O(n), for the slice of even positions
    def min_swaps(self, s: str) -> int:
        ones = s.count("1")
        zeros = len(s) - ones
        if abs(ones - zeros) > 1:
            return -1
        # Each swap fixes one wrong even position and one wrong odd position
        even = s[::2]
        if ones > zeros:
            return even.count("0")
        if zeros > ones:
            return even.count("1")
        return min(even.count("0"), even.count("1"))
