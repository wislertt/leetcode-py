class Solution:
    # Time: O(n)
    # Space: O(1)
    def build_array(self, nums: list[int]) -> list[int]:
        # Store old + n * new in each slot, so old values stay readable as slot % n
        n = len(nums)
        for i in range(n):
            nums[i] += n * (nums[nums[i]] % n)
        for i in range(n):
            nums[i] //= n
        return nums
