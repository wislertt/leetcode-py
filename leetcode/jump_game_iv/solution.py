class Solution:
    # Time: O(n)
    # Space: O(n)
    def min_jumps(self, arr: list[int]) -> int:
        same: dict[int, list[int]] = {}
        for i, value in enumerate(arr):
            same.setdefault(value, []).append(i)

        last = len(arr) - 1
        seen = {0}
        frontier = [0]
        steps = 0
        while last not in seen:
            steps += 1
            reached: list[int] = []
            for i in frontier:
                # pop so each group of equal values is scanned only once
                for j in (i - 1, i + 1, *same.pop(arr[i], ())):
                    if 0 <= j <= last and j not in seen:
                        seen.add(j)
                        reached.append(j)
            frontier = reached
        return steps
