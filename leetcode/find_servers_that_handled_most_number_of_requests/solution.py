import heapq


class Solution:
    # Time: O(k + n log k) for n requests and k servers
    # Space: O(k)
    def busiest_servers(self, k: int, arrival: list[int], load: list[int]) -> list[int]:
        # A free server s is stored as the first request index >= i that is congruent to s mod k
        free = list(range(k))
        busy: list[tuple[int, int]] = []
        counts = [0] * k
        for i, (start, duration) in enumerate(zip(arrival, load, strict=True)):
            while busy and busy[0][0] <= start:
                _, server = heapq.heappop(busy)
                heapq.heappush(free, i + (server - i) % k)
            if free:
                server = heapq.heappop(free) % k
                counts[server] += 1
                heapq.heappush(busy, (start + duration, server))
        best = max(counts)
        return [server for server, count in enumerate(counts) if count == best]
