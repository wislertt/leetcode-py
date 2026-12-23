class Solution:
    # Time: O(log num)
    # Space: O(1)
    def count_even(self, num: int) -> int:
        # Each block of ten alternates parity, so only the parity of num's digit sum matters
        digit_sum = 0
        rest = num
        while rest:
            rest, digit = divmod(rest, 10)
            digit_sum += digit
        return (num - digit_sum % 2) // 2
