class Solution:
    # Time: O(n + p) where p = len(paths)
    # Space: O(n + p)
    def garden_no_adj(self, n: int, paths: list[list[int]]) -> list[int]:
        neighbors: list[list[int]] = [[] for _ in range(n)]
        for x, y in paths:
            neighbors[x - 1].append(y - 1)
            neighbors[y - 1].append(x - 1)

        # At most 3 neighbors, so one of the 4 types is always free
        answer = [0] * n
        for garden in range(n):
            used = {answer[neighbor] for neighbor in neighbors[garden]}
            answer[garden] = next(flower for flower in range(1, 5) if flower not in used)
        return answer
