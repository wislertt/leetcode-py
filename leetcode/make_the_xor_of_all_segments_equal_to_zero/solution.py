from collections import Counter


class Solution:
    # Time: O(n * U) where U = 1024 values, since k <= n groups and at most n distinct values
    # Space: O(U + n) for the DP row, the counts and each group's slice
    def min_changes(self, nums: list[int], k: int) -> int:
        size = 1024
        # kept[x]: most elements kept when the pattern chosen so far XORs to x
        kept = [0] + [-len(nums)] * (size - 1)
        for i in range(k):
            floor = max(kept)
            row = [floor] * size
            for value, count in Counter(nums[i::k]).items():
                for x in range(size):
                    candidate = kept[x ^ value] + count
                    if candidate > row[x]:
                        row[x] = candidate
            kept = row
        return len(nums) - kept[0]
