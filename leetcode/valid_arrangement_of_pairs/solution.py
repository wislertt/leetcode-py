from collections import defaultdict
from itertools import pairwise


class Solution:
    # Time: O(n)
    # Space: O(n)
    def valid_arrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph: defaultdict[int, list[int]] = defaultdict(list)
        balance: defaultdict[int, int] = defaultdict(int)
        for start, end in pairs:
            graph[start].append(end)
            balance[start] += 1
            balance[end] -= 1

        # Hierholzer: an Eulerian path starts at the node with one extra outgoing edge, if any
        first = next((node for node, diff in balance.items() if diff == 1), pairs[0][0])
        stack = [first]
        path: list[int] = []
        while stack:
            if graph[stack[-1]]:
                stack.append(graph[stack[-1]].pop())
            else:
                path.append(stack.pop())

        path.reverse()
        return [[start, end] for start, end in pairwise(path)]
