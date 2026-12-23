class Solution:
    # Time: O(n)
    # Space: O(n)
    def distance_to_cycle(self, n: int, edges: list[list[int]]) -> list[int]:
        graph: list[list[int]] = [[] for _ in range(n)]
        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)

        # Peel leaves until only the cycle keeps a degree above 1
        degree = [len(neighbors) for neighbors in graph]
        leaves = [node for node in range(n) if degree[node] == 1]
        for node in leaves:
            for neighbor in graph[node]:
                degree[neighbor] -= 1
                if degree[neighbor] == 1:
                    leaves.append(neighbor)

        # Multi-source BFS outward from the cycle
        queue = [node for node in range(n) if degree[node] > 1]
        distance = [-1] * n
        for node in queue:
            distance[node] = 0
        for node in queue:
            for neighbor in graph[node]:
                if distance[neighbor] == -1:
                    distance[neighbor] = distance[node] + 1
                    queue.append(neighbor)
        return distance
