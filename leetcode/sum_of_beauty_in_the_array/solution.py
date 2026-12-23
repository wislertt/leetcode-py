class Solution:
    # Time: O(n)
    # Space: O(n)
    def sum_of_beauties(self, nums: list[int]) -> int:
        # suffix_min[i] is the smallest value in nums[i:]
        suffix_min = [nums[-1]] * len(nums)
        for i in range(len(nums) - 2, -1, -1):
            suffix_min[i] = min(nums[i], suffix_min[i + 1])

        total = 0
        prefix_max = nums[0]
        for i in range(1, len(nums) - 1):
            if prefix_max < nums[i] < suffix_min[i + 1]:
                total += 2
            elif nums[i - 1] < nums[i] < nums[i + 1]:
                total += 1
            prefix_max = max(prefix_max, nums[i])
        return total
