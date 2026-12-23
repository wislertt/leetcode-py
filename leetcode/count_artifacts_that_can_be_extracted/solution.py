class Solution:
    # Time: O(a + d), a artifacts of at most 4 cells each, d dug cells
    # Space: O(d)
    def dig_artifacts(self, n: int, artifacts: list[list[int]], dig: list[list[int]]) -> int:
        del n
        dug = {(row, col) for row, col in dig}
        return sum(
            all((r, c) in dug for r in range(r1, r2 + 1) for c in range(c1, c2 + 1))
            for r1, c1, r2, c2 in artifacts
        )
