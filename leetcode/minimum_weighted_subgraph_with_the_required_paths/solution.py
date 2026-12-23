import heapq


class Solution:
    # Time: O(n + m log m), m = len(edges)
    # Space: O(n + m)
    def minimum_weight(
        self, n: int, edges: list[list[int]], src1: int, src2: int, dest: int
    ) -> int:
        graph: list[list[tuple[int, int]]] = [[] for _ in range(n)]
        reverse: list[list[tuple[int, int]]] = [[] for _ in range(n)]
        for u, v, w in edges:
            graph[u].append((v, w))
            reverse[v].append((u, w))

        def dijkstra(adjacent: list[list[tuple[int, int]]], source: int) -> list[int]:
            dist = [-1] * n
            heap = [(0, source)]
            while heap:
                d, node = heapq.heappop(heap)
                if dist[node] != -1:
                    continue
                dist[node] = d
                for nxt, w in adjacent[node]:
                    if dist[nxt] == -1:
                        heapq.heappush(heap, (d + w, nxt))
            return dist

        distances = zip(
            dijkstra(graph, src1),
            dijkstra(graph, src2),
            dijkstra(reverse, dest),
            strict=True,
        )
        return min((a + b + c for a, b, c in distances if -1 not in (a, b, c)), default=-1)
