class Solution:
    # Time: O(n)
    # Space: O(1)
    def sum_odd_length_subarrays(self, arr: list[int]) -> int:
        n = len(arr)
        total = 0
        for i, value in enumerate(arr):
            # (i + 1) * (n - i) subarrays contain index i, and half (rounded up) have odd length
            total += value * (((i + 1) * (n - i) + 1) // 2)
        return total
