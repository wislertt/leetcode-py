class Solution:
    # Time: O(n)
    # Space: O(1)
    def number_of_ways(self, s: str) -> int:
        zeros = ones = zero_one = one_zero = total = 0
        for building in s:
            if building == "0":
                total += zero_one
                one_zero += ones
                zeros += 1
            else:
                total += one_zero
                zero_one += zeros
                ones += 1
        return total
