class Solution:
    # Time: O(n)
    # Space: O(1) besides the output
    def prefixes_div_by5(self, nums: list[int]) -> list[bool]:
        result: list[bool] = []
        remainder = 0
        for bit in nums:
            remainder = (remainder * 2 + bit) % 5
            result.append(remainder == 0)
        return result
