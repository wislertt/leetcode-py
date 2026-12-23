class Solution:
    # Time: O(n)
    # Space: O(n)
    def count_sub_trees(self, n: int, edges: list[list[int]], labels: str) -> list[int]:
        graph: list[list[int]] = [[] for _ in range(n)]
        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)

        result = [0] * n
        seen = dict.fromkeys(labels, 0)
        stack = [(0, -1, False)]
        while stack:
            node, parent, done = stack.pop()
            label = labels[node]
            if done:
                # Labels seen since entering the node all belong to its subtree
                result[node] += seen[label]
                continue
            result[node] = -seen[label]
            seen[label] += 1
            children = ((child, node, False) for child in graph[node] if child != parent)
            stack.extend([(node, parent, True), *children])
        return result
