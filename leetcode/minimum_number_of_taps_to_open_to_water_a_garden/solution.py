class Solution:
    # Time: O(n)
    # Space: O(n)
    def min_taps(self, n: int, ranges: list[int]) -> int:
        # furthest[x] is the furthest right end among taps whose interval starts at x
        furthest = [0] * (n + 1)
        for i, radius in enumerate(ranges):
            left = max(0, i - radius)
            furthest[left] = max(furthest[left], i + radius)

        taps = 0
        end = 0
        reach = 0
        for x in range(n):
            reach = max(reach, furthest[x])
            if x == end:
                if reach <= x:
                    return -1
                taps += 1
                end = reach
        return taps
