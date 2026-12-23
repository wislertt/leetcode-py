from itertools import islice


class Solution:
    # Time: O(min(n, k))
    # Space: O(1)
    def maximum_top(self, nums: list[int], k: int) -> int:
        n = len(nums)
        if n == 1:
            return -1 if k % 2 else nums[0]
        # nums[i] with i < k - 1 can be popped and added back last
        best = max(islice(nums, max(k - 1, 0)), default=-1)
        # nums[k] is left on top by popping k times
        return max(best, nums[k]) if k < n else best
