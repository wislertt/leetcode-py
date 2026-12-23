class Solution:
    # Time: O(m + n log m) amortized, n = days, m = largest end
    # Space: O(m + n)
    def amount_painted(self, paint: list[list[int]]) -> list[int]:
        # jump[x] > 0: cells x to jump[x] - 1 are all painted
        jump = [0] * max(end for _, end in paint)
        worklog: list[int] = []
        for start, end in paint:
            cell, new_area = start, 0
            while cell < end:
                skip = jump[cell]
                if skip:
                    jump[cell] = max(skip, end)
                    cell = skip
                else:
                    jump[cell] = end
                    new_area += 1
                    cell += 1
            worklog.append(new_area)
        return worklog
