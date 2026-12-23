from bisect import bisect_left


class Solution:
    # Time: O(n + m log n), n = len(target), m = len(arr)
    # Space: O(n)
    def min_operations(self, target: list[int], arr: list[int]) -> int:
        position = {value: index for index, value in enumerate(target)}
        # tails[i] is the smallest target index ending an increasing run of length i + 1
        tails: list[int] = []
        for value in arr:
            index = position.get(value)
            if index is None:
                continue
            slot = bisect_left(tails, index)
            tails[slot : slot + 1] = [index]
        return len(target) - len(tails)
