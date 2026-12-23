class Solution:
    # Time: O(n)
    # Space: O(n)
    def get_maximum_generated(self, n: int) -> int:
        if n == 0:
            return 0
        nums = [0, 1]
        for i in range(2, n + 1):
            half = i // 2
            nums.append(nums[half] + nums[half + 1] if i % 2 else nums[half])
        return max(nums)
