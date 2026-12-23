class Solution:
    # Time: O(d) where d is the number of digits in num
    # Space: O(d)
    def max_diff(self, num: int) -> int:
        digits = str(num)

        high = digits
        for digit in digits:
            if digit != "9":
                high = digits.replace(digit, "9")
                break

        low = digits
        if digits[0] != "1":
            low = digits.replace(digits[0], "1")
        else:
            for digit in digits[1:]:
                if digit not in "01":
                    low = digits.replace(digit, "0")
                    break

        return int(high) - int(low)
