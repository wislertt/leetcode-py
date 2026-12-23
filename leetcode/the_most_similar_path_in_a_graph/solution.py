class Solution:
    # Time: O(L * (n + m)) for L = len(target_path), n cities and m roads
    # Space: O(L * n + m)
    def most_similar(
        self, n: int, roads: list[list[int]], names: list[str], target_path: list[str]
    ) -> list[int]:
        graph: list[list[int]] = [[] for _ in range(n)]
        for a, b in roads:
            graph[a].append(b)
            graph[b].append(a)

        cost = [int(name != target_path[0]) for name in names]
        parents: list[list[int]] = []
        for wanted in target_path[1:]:
            previous = [min(graph[city], key=cost.__getitem__) for city in range(n)]
            cost = [cost[previous[city]] + (names[city] != wanted) for city in range(n)]
            parents.append(previous)

        path = [min(range(n), key=cost.__getitem__)]
        for previous in reversed(parents):
            path.append(previous[path[-1]])
        return path[::-1]
