import heapq


class Solution:
    # Time: O(m * (n + k log n)) for m rows of n values, keeping k sums per row
    # Space: O(n + k)
    def kth_smallest(self, mat: list[list[int]], k: int) -> int:
        sums = [0]
        for row in mat:
            # One entry per column, pointing at its next unused previous sum
            heap = [(sums[0] + value, 0, column) for column, value in enumerate(row)]
            heapq.heapify(heap)
            merged: list[int] = []
            while heap and len(merged) < k:
                total, index, column = heapq.heappop(heap)
                merged.append(total)
                if index + 1 < len(sums):
                    heapq.heappush(heap, (sums[index + 1] + row[column], index + 1, column))
            sums = merged
        return sums[k - 1]
