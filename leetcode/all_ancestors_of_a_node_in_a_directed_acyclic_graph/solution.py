class Solution:
    # Time: O(n * (n + m)) for m edges
    # Space: O(n^2 + m), the output included
    def get_ancestors(self, n: int, edges: list[list[int]]) -> list[list[int]]:
        graph: list[list[int]] = [[] for _ in range(n)]
        for source, target in edges:
            graph[source].append(target)

        ancestors: list[list[int]] = [[] for _ in range(n)]
        for ancestor in range(n):
            stack = [ancestor]
            while stack:
                for node in graph[stack.pop()]:
                    # Sources run in ascending order, so a visited node ends with this one
                    if not ancestors[node] or ancestors[node][-1] != ancestor:
                        ancestors[node].append(ancestor)
                        stack.append(node)
        return ancestors
