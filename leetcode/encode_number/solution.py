class Solution:
    # Time: O(log num)
    # Space: O(log num)
    def encode(self, num: int) -> str:
        # num is the (num + 1)-th binary string with its leading 1 removed
        return bin(num + 1)[3:]
