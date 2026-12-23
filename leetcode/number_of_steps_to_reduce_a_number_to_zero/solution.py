class Solution:
    # Time: O(log num)
    # Space: O(1)
    def number_of_steps(self, num: int) -> int:
        if num == 0:
            return 0
        # one halving per bit after the first, plus one subtraction per set bit
        return num.bit_length() - 1 + num.bit_count()
