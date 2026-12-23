class Solution:
    # Time: O(log(min(num1, num2)))
    # Space: O(1)
    def count_operations(self, num1: int, num2: int) -> int:
        operations = 0
        while num1 and num2:
            # A run of equal subtractions is one Euclidean division
            quotient, remainder = divmod(num1, num2)
            operations += quotient
            num1, num2 = num2, remainder
        return operations
