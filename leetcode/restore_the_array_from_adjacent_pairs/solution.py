class Solution:
    # Time: O(n)
    # Space: O(n)
    def restore_array(self, adjacent_pairs: list[list[int]]) -> list[int]:
        graph: dict[int, list[int]] = {}
        for u, v in adjacent_pairs:
            graph.setdefault(u, []).append(v)
            graph.setdefault(v, []).append(u)

        start = next(node for node, neighbors in graph.items() if len(neighbors) == 1)
        result = [start, graph[start][0]]
        while len(result) < len(graph):
            first, second = graph[result[-1]]
            result.append(second if first == result[-2] else first)
        return result
