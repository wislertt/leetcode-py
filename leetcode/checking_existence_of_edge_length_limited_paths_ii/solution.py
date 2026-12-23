class DistanceLimitedPathsExist:
    # Time: O(n + m log m + m log n) for m edges
    # Space: O(n + m)
    def __init__(self, n: int, edge_list: list[list[int]]) -> None:
        # Union by rank without path compression keeps each link's weight, so depth is O(log n)
        self.parent = list(range(n))
        self.weight = [0] * n
        rank = [0] * n
        for u, v, dis in sorted(edge_list, key=lambda edge: edge[2]):
            root_u, root_v = self._find(u, dis + 1), self._find(v, dis + 1)
            if root_u == root_v:
                continue
            if rank[root_u] < rank[root_v]:
                root_u, root_v = root_v, root_u
            self.parent[root_v] = root_u
            self.weight[root_v] = dis
            if rank[root_u] == rank[root_v]:
                rank[root_u] += 1

    # Time: O(log n)
    # Space: O(1)
    def query(self, p: int, q: int, limit: int) -> bool:
        return self._find(p, limit) == self._find(q, limit)

    # Time: O(log n)
    # Space: O(1)
    def _find(self, node: int, limit: int) -> int:
        while self.parent[node] != node and self.weight[node] < limit:
            node = self.parent[node]
        return node
