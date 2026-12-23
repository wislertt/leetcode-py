class Solution:
    # Time: O(n^2)
    # Space: O(n^2)
    def unhappy_friends(self, n: int, preferences: list[list[int]], pairs: list[list[int]]) -> int:
        rank = [[0] * n for _ in range(n)]
        for person, row in enumerate(preferences):
            for position, friend in enumerate(row):
                rank[person][friend] = position

        partner = [0] * n
        for x, y in pairs:
            partner[x], partner[y] = y, x

        return sum(
            any(rank[u][x] < rank[u][partner[u]] for u in preferences[x][: rank[x][partner[x]]])
            for x in range(n)
        )
