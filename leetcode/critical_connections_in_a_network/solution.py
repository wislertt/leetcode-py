class Solution:
    # Time: O(V + E)
    # Space: O(V + E)
    def critical_connections(self, n: int, connections: list[list[int]]) -> list[list[int]]:
        graph: list[list[int]] = [[] for _ in range(n)]
        for a, b in connections:
            graph[a].append(b)
            graph[b].append(a)

        parent = [-1] * n
        discovered = [-1] * n
        low = [0] * n
        discovered[0] = 0
        clock = 1
        bridges: list[list[int]] = []

        # An explicit stack, because a path of 10^5 servers exceeds the recursion limit
        stack = [(0, iter(graph[0]))]
        while stack:
            node, neighbors = stack[-1]
            for neighbor in neighbors:
                if discovered[neighbor] == -1:
                    parent[neighbor] = node
                    discovered[neighbor] = low[neighbor] = clock
                    clock += 1
                    stack.append((neighbor, iter(graph[neighbor])))
                    break
                if neighbor != parent[node]:
                    low[node] = min(low[node], discovered[neighbor])
            else:
                stack.pop()
                above = parent[node]
                if above != -1:
                    low[above] = min(low[above], low[node])
                    if low[node] > discovered[above]:
                        bridges.append([above, node])

        return bridges
