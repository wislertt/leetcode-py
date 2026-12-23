class Solution:
    # Time: O(d log d), d is the number of digits of num
    # Space: O(d)
    def smallest_number(self, num: int) -> int:
        if num == 0:
            return 0
        digits = sorted(str(abs(num)))
        if num < 0:
            return -int("".join(reversed(digits)))
        first = next(i for i, digit in enumerate(digits) if digit != "0")
        digits.insert(0, digits.pop(first))
        return int("".join(digits))
