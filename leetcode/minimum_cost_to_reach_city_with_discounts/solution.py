import heapq


class Solution:
    # V = n cities, E = highways, K = discounts
    # Time: O(V + E * (K + 1) * log(E * (K + 1)))
    # Space: O(V + E * (K + 1))
    def minimum_cost(self, n: int, highways: list[list[int]], discounts: int) -> int:
        graph: list[list[tuple[int, int]]] = [[] for _ in range(n)]
        for a, b, toll in highways:
            graph[a].append((b, toll))
            graph[b].append((a, toll))

        # A city is expanded again only when reached with fewer discounts used than before.
        fewest_used = [discounts + 1] * n
        heap = [(0, 0, 0)]
        while heap:
            cost, used, city = heapq.heappop(heap)
            if city == n - 1:
                return cost
            if used >= fewest_used[city]:
                continue
            fewest_used[city] = used
            for neighbor, toll in graph[city]:
                heapq.heappush(heap, (cost + toll, used, neighbor))
                if used < discounts:
                    heapq.heappush(heap, (cost + toll // 2, used + 1, neighbor))
        return -1
