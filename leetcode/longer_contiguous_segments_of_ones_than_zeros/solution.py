class Solution:
    # Time: O(n)
    # Space: O(1)
    def check_zero_ones(self, s: str) -> bool:
        longest = {"0": 0, "1": 0}
        run = 0
        previous = ""
        for char in s:
            run = run + 1 if char == previous else 1
            previous = char
            longest[char] = max(longest[char], run)
        return longest["1"] > longest["0"]
