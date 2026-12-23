class Solution:
    # Time: O(m * n)
    # Space: O(n) for the output
    def find_ball(self, grid: list[list[int]]) -> list[int]:
        n = len(grid[0])
        answer: list[int] = []
        for start in range(n):
            col = start
            for row in grid:
                nxt = col + row[col]
                # Stuck on a wall, or on a V with the neighbouring board
                if not 0 <= nxt < n or row[nxt] != row[col]:
                    col = -1
                    break
                col = nxt
            answer.append(col)
        return answer
