class Solution:
    # Time: O(n * d), d is the number of digits in the largest value
    # Space: O(d)
    def find_numbers(self, nums: list[int]) -> int:
        return sum(len(str(num)) % 2 == 0 for num in nums)
