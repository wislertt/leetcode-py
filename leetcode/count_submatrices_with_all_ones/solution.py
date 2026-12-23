class Solution:
    # Time: O(m * n)
    # Space: O(n)
    def num_submat(self, mat: list[list[int]]) -> int:
        heights = [0] * len(mat[0])
        total = 0
        for row in mat:
            heights = [h + 1 if cell else 0 for h, cell in zip(heights, row, strict=True)]
            # counts[c]: all-ones submatrices whose bottom-right cell is in column c
            counts = [0] * len(heights)
            stack: list[int] = []
            for col, height in enumerate(heights):
                while stack and heights[stack[-1]] >= height:
                    stack.pop()
                left = stack[-1] if stack else -1
                counts[col] = height * (col - left) + (counts[left] if stack else 0)
                stack.append(col)
            total += sum(counts)
        return total
