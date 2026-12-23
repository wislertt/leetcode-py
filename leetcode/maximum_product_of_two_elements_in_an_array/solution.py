class Solution:
    # Time: O(n)
    # Space: O(1)
    def max_product(self, nums: list[int]) -> int:
        largest = second = 0
        for num in nums:
            if num > largest:
                largest, second = num, largest
            elif num > second:
                second = num
        return (largest - 1) * (second - 1)
