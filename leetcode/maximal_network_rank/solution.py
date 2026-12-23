class Solution:
    # Time: O(n + m) for n cities and m roads
    # Space: O(n)
    def maximal_network_rank(self, n: int, roads: list[list[int]]) -> int:
        degree = [0] * n
        for a, b in roads:
            degree[a] += 1
            degree[b] += 1

        first = max(degree)
        top = {city for city, d in enumerate(degree) if d == first}
        if len(top) > 1:
            linked = sum(a in top and b in top for a, b in roads)
            all_linked = linked == len(top) * (len(top) - 1) // 2
            return 2 * first - all_linked

        second = max(d for d in degree if d < first)
        runners = {city for city, d in enumerate(degree) if d == second}
        linked = sum((a in top and b in runners) or (b in top and a in runners) for a, b in roads)
        return first + second - (linked == len(runners))
