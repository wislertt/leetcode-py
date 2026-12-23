class Solution:
    # Time: O(n)
    # Space: O(1)
    def count_hill_valley(self, nums: list[int]) -> int:
        count = 0
        left = nums[0]
        for i in range(1, len(nums) - 1):
            cur, right = nums[i], nums[i + 1]
            # Judge a run of equal values once, at its last index.
            if cur == right:
                continue
            if left < cur > right or left > cur < right:
                count += 1
            left = cur
        return count
