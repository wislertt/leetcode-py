class Solution:
    # Time: O(n + m * sqrt(m))
    # Space: O(n + m)
    def min_trio_degree(self, n: int, edges: list[list[int]]) -> int:
        degree = [0] * (n + 1)
        for u, v in edges:
            degree[u] += 1
            degree[v] += 1

        # Point each edge from the lower (degree, id) end, so out-degree is O(sqrt(m))
        out: list[set[int]] = [set() for _ in range(n + 1)]
        for u, v in edges:
            if (degree[u], u) > (degree[v], v):
                u, v = v, u
            out[u].add(v)

        best = -1
        for u in range(1, n + 1):
            for v in out[u]:
                for w in out[u] & out[v]:
                    trio_degree = degree[u] + degree[v] + degree[w] - 6
                    if best == -1 or trio_degree < best:
                        best = trio_degree
        return best
