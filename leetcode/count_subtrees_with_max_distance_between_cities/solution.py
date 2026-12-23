class Solution:
    # Count each subtree once, at its lexicographically smallest diameter pair.
    # Time: O(n^3) for O(n^2) pairs with one O(n) walk each, plus O(n^2) distances
    # Space: O(n^2) for the distance table, adjacency lists and output
    def count_subgraphs_for_each_diameter(self, n: int, edges: list[list[int]]) -> list[int]:
        adj: list[list[int]] = [[] for _ in range(n)]
        for u, v in edges:
            adj[u - 1].append(v - 1)
            adj[v - 1].append(u - 1)

        dist = [[0] * n for _ in range(n)]

        def fill(source: int, node: int, parent: int) -> None:
            for child in adj[node]:
                if child != parent:
                    dist[source][child] = dist[source][node] + 1
                    fill(source, child, node)

        for source in range(n):
            fill(source, source, -1)

        def count(i: int, j: int, node: int, parent: int) -> int:
            d = dist[i][j]
            ways = 1
            for child in adj[node]:
                if child == parent:
                    continue
                if dist[i][child] + dist[child][j] == d:
                    ways *= count(i, j, child, node)
                    continue
                # A tie with a smaller pair means that pair counts the subtree instead.
                too_far_from_i = dist[i][child] > d or (dist[i][child] == d and child < j)
                too_far_from_j = dist[j][child] > d or (dist[j][child] == d and child < i)
                if not (too_far_from_i or too_far_from_j):
                    ways *= 1 + count(i, j, child, node)
            return ways

        result = [0] * (n - 1)
        for i in range(n):
            for j in range(i + 1, n):
                result[dist[i][j] - 1] += count(i, j, i, -1)
        return result
