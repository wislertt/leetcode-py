class Solution:
    # Time: O(1)
    # Space: O(1)
    def is_same_after_reversals(self, num: int) -> bool:
        # Only trailing zeros are lost, and zero itself has none to lose
        return num == 0 or num % 10 != 0
