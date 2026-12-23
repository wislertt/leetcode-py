class Solution:
    # Time: O(log num)
    # Space: O(log num)
    def maximum_69_number(self, num: int) -> int:
        # Changing the leftmost 6 gains the largest place value.
        return int(str(num).replace("6", "9", 1))
