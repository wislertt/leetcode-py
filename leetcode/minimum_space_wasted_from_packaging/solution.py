from bisect import bisect_right


class Solution:
    # Time: O(n log n + m + k log k + k log n), n packages, m suppliers, k box sizes in total
    # Space: O(n + k)
    def min_wasted_space(self, packages: list[int], boxes: list[list[int]]) -> int:
        ordered = sorted(packages)
        largest = ordered[-1]
        best = -1
        for supplier in boxes:
            sizes = sorted(supplier)
            if sizes[-1] < largest:
                continue
            used = 0
            placed = 0
            for size in sizes:
                end = bisect_right(ordered, size, lo=placed)
                used += size * (end - placed)
                placed = end
                if placed == len(ordered):
                    break
            if best == -1 or used < best:
                best = used
        if best == -1:
            return -1
        return (best - sum(ordered)) % 1_000_000_007
