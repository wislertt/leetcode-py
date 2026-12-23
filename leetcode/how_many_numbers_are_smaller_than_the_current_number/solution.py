class Solution:
    # Time: O(n + k), n = len(nums), k = value range (101)
    # Space: O(n + k) with the output
    def smaller_numbers_than_current(self, nums: list[int]) -> list[int]:
        counts = [0] * 101
        for value in nums:
            counts[value] += 1
        smaller = [0] * 101
        for value in range(1, 101):
            smaller[value] = smaller[value - 1] + counts[value - 1]
        return [smaller[value] for value in nums]
