import bisect


class Solution:
    # Time: O((n + m) log m) for n = len(arr1), m = len(arr2)
    # Space: O(m)
    def find_the_distance_value(self, arr1: list[int], arr2: list[int], d: int) -> int:
        ordered = sorted(arr2)
        count = 0
        for x in arr1:
            i = bisect.bisect_left(ordered, x - d)
            if i == len(ordered) or ordered[i] > x + d:
                count += 1
        return count
