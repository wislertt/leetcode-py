from collections import Counter


class Solution:
    # Time: O(n + m * 2^m + u * 3^m), u = unique values in nums, m = len(quantity)
    # Space: O(u + 2^m)
    def can_distribute(self, nums: list[int], quantity: list[int]) -> bool:
        full = (1 << len(quantity)) - 1
        need = [0] * (full + 1)
        for mask in range(1, full + 1):
            low = mask & -mask
            need[mask] = need[mask ^ low] + quantity[low.bit_length() - 1]

        # reachable[mask]: the customers in mask can all be served by the values seen so far
        reachable = [True] + [False] * full
        for count in Counter(nums).values():
            # descending order keeps every smaller mask at its value from the previous count
            for mask in range(full, 0, -1):
                sub = mask
                while sub and not reachable[mask]:
                    reachable[mask] = need[sub] <= count and reachable[mask ^ sub]
                    sub = (sub - 1) & mask
        return reachable[full]
