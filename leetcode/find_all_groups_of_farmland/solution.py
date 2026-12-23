class Solution:
    # Time: O(m * n)
    # Space: O(g) for the g groups returned
    def find_farmland(self, land: list[list[int]]) -> list[list[int]]:
        rows, cols = len(land), len(land[0])
        groups: list[list[int]] = []
        for r in range(rows):
            for c in range(cols):
                # Only a top left corner has no farmland above it or to its left
                if not land[r][c] or (r and land[r - 1][c]) or (c and land[r][c - 1]):
                    continue
                bottom, right = r, c
                while bottom + 1 < rows and land[bottom + 1][c]:
                    bottom += 1
                while right + 1 < cols and land[r][right + 1]:
                    right += 1
                groups.append([r, c, bottom, right])
        return groups
