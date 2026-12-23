class Solution:
    # Time: O(n)
    # Space: O(1)
    def count_good_rectangles(self, rectangles: list[list[int]]) -> int:
        max_len = count = 0
        for length, width in rectangles:
            side = min(length, width)
            if side > max_len:
                max_len, count = side, 1
            elif side == max_len:
                count += 1
        return count
