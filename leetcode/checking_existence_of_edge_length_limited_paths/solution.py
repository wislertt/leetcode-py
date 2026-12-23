class Solution:
    # Time: O(n + e log e + q log q + (e + q) * alpha(n)) for e edges and q queries
    # Space: O(n + e + q)
    def distance_limited_paths_exist(
        self, n: int, edge_list: list[list[int]], queries: list[list[int]]
    ) -> list[bool]:
        parent = list(range(n))
        size = [1] * n

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        edges = sorted(edge_list, key=lambda edge: edge[2])
        order = sorted(range(len(queries)), key=lambda i: queries[i][2])
        answer = [False] * len(queries)
        used = 0

        for i in order:
            p, q, limit = queries[i]
            while used < len(edges) and edges[used][2] < limit:
                u, v, _ = edges[used]
                root_u, root_v = find(u), find(v)
                if root_u != root_v:
                    if size[root_u] < size[root_v]:
                        root_u, root_v = root_v, root_u
                    parent[root_v] = root_u
                    size[root_u] += size[root_v]
                used += 1
            answer[i] = find(p) == find(q)

        return answer
