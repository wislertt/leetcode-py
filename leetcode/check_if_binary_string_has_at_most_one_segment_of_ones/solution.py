class Solution:
    # Time: O(n)
    # Space: O(1)
    def check_ones_segment(self, s: str) -> bool:
        # s starts with '1', so a second segment exists exactly when a '1' follows a '0'
        return "01" not in s
