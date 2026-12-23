class Solution:
    # Time: O(n)
    # Space: O(1)
    def count_special_subsequences(self, nums: list[int]) -> int:
        mod = 1_000_000_007
        zeros = ones = twos = 0
        for num in nums:
            if num == 0:
                zeros = (2 * zeros + 1) % mod
            elif num == 1:
                ones = (2 * ones + zeros) % mod
            else:
                twos = (2 * twos + ones) % mod
        return twos
