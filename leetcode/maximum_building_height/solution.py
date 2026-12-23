import itertools


class Solution:
    # Time: O(m log m) for m restrictions: sorting, then two linear passes
    # Space: O(m) for the sorted copy of the restrictions
    def max_building(self, n: int, restrictions: list[list[int]]) -> int:
        caps = [[1, 0], *sorted([i, h] for i, h in restrictions)]
        for i in range(1, len(caps)):
            caps[i][1] = min(caps[i][1], caps[i - 1][1] + caps[i][0] - caps[i - 1][0])
        for i in range(len(caps) - 2, -1, -1):
            caps[i][1] = min(caps[i][1], caps[i + 1][1] + caps[i + 1][0] - caps[i][0])

        last_id, last_height = caps[-1]
        best = last_height + n - last_id
        for (a, ha), (b, hb) in itertools.pairwise(caps):
            best = max(best, (ha + hb + b - a) // 2)
        return best
