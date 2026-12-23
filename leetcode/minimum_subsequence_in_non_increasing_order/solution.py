class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def min_subsequence(self, nums: list[int]) -> list[int]:
        total = sum(nums)
        picked: list[int] = []
        picked_sum = 0
        for num in sorted(nums, reverse=True):
            picked.append(num)
            picked_sum += num
            if 2 * picked_sum > total:
                break
        return picked
