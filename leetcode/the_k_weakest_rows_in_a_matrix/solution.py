import heapq
from bisect import bisect_left


class Solution:
    # Time: O(m log n + m log k)
    # Space: O(k)
    def k_weakest_rows(self, mat: list[list[int]], k: int) -> list[int]:
        # Soldiers come first, so the first civilian's position is the soldier count.
        strengths = ((bisect_left(row, True, key=lambda x: x == 0), i) for i, row in enumerate(mat))
        return [i for _, i in heapq.nsmallest(k, strengths)]
