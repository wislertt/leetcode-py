class Solution:
    # Time: O(n)
    # Space: O(1)
    def sum_of_digits(self, nums: list[int]) -> int:
        smallest = min(nums)
        digit_sum = 0
        while smallest:
            smallest, digit = divmod(smallest, 10)
            digit_sum += digit
        return 1 - digit_sum % 2
