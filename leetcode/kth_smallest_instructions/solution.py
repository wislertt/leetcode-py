import math


class Solution:
    # Time: O((row + column) * m * M), m = min(row, column), M = cost of one big-int operation
    # Space: O(row + column)
    def kth_smallest_path(self, destination: list[int], k: int) -> str:
        row, column = destination
        path: list[str] = []
        while row and column:
            # Number of paths that start with "H" from here
            with_h = math.comb(row + column - 1, row)
            if k <= with_h:
                path.append("H")
                column -= 1
            else:
                path.append("V")
                k -= with_h
                row -= 1
        path.extend(["H" * column, "V" * row])
        return "".join(path)
