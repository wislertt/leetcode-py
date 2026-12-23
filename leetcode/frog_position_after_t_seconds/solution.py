class Solution:
    # Time: O(n)
    # Space: O(n)
    def frog_position(self, n: int, edges: list[list[int]], t: int, target: int) -> float:
        neighbors: list[list[int]] = [[] for _ in range(n + 1)]
        for a, b in edges:
            neighbors[a].append(b)
            neighbors[b].append(a)

        stack = [(1, 0, 0, 1)]  # vertex, parent, seconds, number of equally likely paths
        while stack:
            vertex, parent, seconds, paths = stack.pop()
            children = [child for child in neighbors[vertex] if child != parent]
            if vertex == target:
                stays = seconds == t or (seconds < t and not children)
                return 1 / paths if stays else 0.0
            if seconds < t:
                for child in children:
                    stack.append((child, vertex, seconds + 1, paths * len(children)))
        return 0.0
