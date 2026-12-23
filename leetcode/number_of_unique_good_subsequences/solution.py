class Solution:
    # Time: O(n)
    # Space: O(1)
    def number_of_unique_good_subsequences(self, binary: str) -> int:
        mod = 1_000_000_007
        # Distinct subsequences starting with "1", grouped by last digit.
        end_zero = end_one = has_zero = 0
        for digit in binary:
            if digit == "1":
                end_one = (end_zero + end_one + 1) % mod
            else:
                end_zero = (end_zero + end_one) % mod
                has_zero = 1
        return (end_zero + end_one + has_zero) % mod
