class Solution:
    # Time: O(d) where d is the number of digits of num
    # Space: O(d)
    def largest_integer(self, num: int) -> int:
        digits = str(num)
        odd = iter("".join(digit * digits.count(digit) for digit in "97531"))
        even = iter("".join(digit * digits.count(digit) for digit in "86420"))
        return int("".join(next(odd if int(digit) % 2 else even) for digit in digits))
