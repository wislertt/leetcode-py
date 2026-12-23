class Solution:
    # Time: O(n + m), m = len(edges)
    # Space: O(n + m)
    def valid_path(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        graph: list[list[int]] = [[] for _ in range(n)]
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        seen = {source}
        stack = [source]
        while stack:
            node = stack.pop()
            if node == destination:
                return True
            for neighbor in graph[node]:
                if neighbor not in seen:
                    seen.add(neighbor)
                    stack.append(neighbor)
        return False
