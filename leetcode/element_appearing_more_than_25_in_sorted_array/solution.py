import bisect


class Solution:
    # Time: O(log n)
    # Space: O(1)
    def find_special_integer(self, arr: list[int]) -> int:
        n = len(arr)
        # A run longer than n // 4 must cover one of the quartile positions
        for index in (n // 4, n // 2, 3 * n // 4):
            value = arr[index]
            if bisect.bisect_right(arr, value) - bisect.bisect_left(arr, value) > n // 4:
                return value
        raise ValueError("no element appears more than 25% of the time")
