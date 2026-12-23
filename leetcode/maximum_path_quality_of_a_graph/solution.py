import heapq


class Solution:
    # Backtracking pruned by shortest time back to node 0, d = max_time // min edge time <= 10
    # Time: O(n + E log E + 4^d)
    # Space: O(n + E + d)
    def maximal_path_quality(self, values: list[int], edges: list[list[int]], max_time: int) -> int:
        graph: list[list[tuple[int, int]]] = [[] for _ in values]
        for u, v, time in edges:
            graph[u].append((v, time))
            graph[v].append((u, time))

        back = [max_time + 1] * len(values)
        back[0] = 0
        heap = [(0, 0)]
        while heap:
            dist, node = heapq.heappop(heap)
            if dist > back[node]:
                continue
            for nxt, time in graph[node]:
                if dist + time < back[nxt]:
                    back[nxt] = dist + time
                    heapq.heappush(heap, (back[nxt], nxt))

        visits = [0] * len(values)
        visits[0] = 1
        best = values[0]

        def dfs(node: int, spent: int, quality: int) -> None:
            nonlocal best
            if node == 0:
                best = max(best, quality)
            for nxt, time in graph[node]:
                if spent + time + back[nxt] <= max_time:
                    gain = 0 if visits[nxt] else values[nxt]
                    visits[nxt] += 1
                    dfs(nxt, spent + time, quality + gain)
                    visits[nxt] -= 1

        dfs(0, 0, values[0])
        return best
