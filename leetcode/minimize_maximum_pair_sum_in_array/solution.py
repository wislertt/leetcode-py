class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def min_pair_sum(self, nums: list[int]) -> int:
        ordered = sorted(nums)
        half = len(ordered) // 2
        return max(ordered[i] + ordered[-1 - i] for i in range(half))
