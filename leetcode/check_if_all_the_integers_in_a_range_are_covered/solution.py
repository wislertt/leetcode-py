class Solution:
    # Time: O(n + m) for n ranges, m = max(right, largest end)
    # Space: O(m)
    def is_covered(self, ranges: list[list[int]], left: int, right: int) -> bool:
        size = max(right, max(end for _, end in ranges)) + 2
        diff = [0] * size
        for start, end in ranges:
            diff[start] += 1
            diff[end + 1] -= 1

        active = 0
        for x in range(right + 1):
            active += diff[x]
            if x >= left and active == 0:
                return False
        return True
