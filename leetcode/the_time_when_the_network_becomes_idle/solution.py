class Solution:
    # Time: O(n + m) for n servers and m edges
    # Space: O(n + m)
    def network_becomes_idle(self, edges: list[list[int]], patience: list[int]) -> int:
        graph: list[list[int]] = [[] for _ in patience]
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        dist = [-1] * len(patience)
        dist[0] = 0
        queue = [0]
        latest = 0
        for node in queue:
            for neighbor in graph[node]:
                if dist[neighbor] < 0:
                    dist[neighbor] = dist[node] + 1
                    queue.append(neighbor)
                    round_trip = 2 * dist[neighbor]
                    wait = patience[neighbor]
                    last_sent = (round_trip - 1) // wait * wait
                    latest = max(latest, last_sent + round_trip)
        return latest + 1
