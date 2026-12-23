class Solution:
    # Time: O(n) for n elements in total, since every row has at least one
    # Space: O(n) for the diagonals and the output
    def find_diagonal_order(self, nums: list[list[int]]) -> list[int]:
        diagonals: list[list[int]] = []
        for i, row in enumerate(nums):
            for j, value in enumerate(row):
                if i + j == len(diagonals):
                    diagonals.append([])
                diagonals[i + j].append(value)
        return [value for diagonal in diagonals for value in reversed(diagonal)]
