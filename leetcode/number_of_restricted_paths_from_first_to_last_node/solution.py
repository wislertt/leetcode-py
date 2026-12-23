import heapq


class Solution:
    # Time: O((n + e) log n)
    # Space: O(n + e)
    def count_restricted_paths(self, n: int, edges: list[list[int]]) -> int:
        mod = 1_000_000_007
        graph: list[list[tuple[int, int]]] = [[] for _ in range(n + 1)]
        for u, v, weight in edges:
            graph[u].append((v, weight))
            graph[v].append((u, weight))

        dist = [-1] * (n + 1)
        dist[n] = 0
        ways = [0] * (n + 1)
        ways[n] = 1
        heap = [(0, n)]
        while heap:
            d, node = heapq.heappop(heap)
            if d > dist[node]:
                continue
            # Every strictly closer neighbor was popped earlier, so its count is final
            for neighbor, weight in graph[node]:
                candidate = d + weight
                if dist[neighbor] == -1 or candidate < dist[neighbor]:
                    dist[neighbor] = candidate
                    heapq.heappush(heap, (candidate, neighbor))
                elif dist[neighbor] < d:
                    ways[node] = (ways[node] + ways[neighbor]) % mod
            if node == 1:
                break
        return ways[1]
