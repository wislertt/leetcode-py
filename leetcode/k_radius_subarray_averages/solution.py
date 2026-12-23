class Solution:
    # Time: O(n)
    # Space: O(n) for the output
    def get_averages(self, nums: list[int], k: int) -> list[int]:
        n = len(nums)
        width = 2 * k + 1
        averages = [-1] * n
        window = 0
        for i, value in enumerate(nums):
            window += value
            if i >= width:
                window -= nums[i - width]
            if i >= width - 1:
                averages[i - k] = window // width
        return averages
