from math import gcd


class Solution:
    # Time: O(n * k + k^2 * log k), k = 50 distinct values
    # Space: O(n + k^2)
    def get_coprimes(self, nums: list[int], edges: list[list[int]]) -> list[int]:
        values = range(1, 51)
        coprimes = [()] + [tuple(b for b in values if gcd(a, b) == 1) for a in values]
        graph: list[list[int]] = [[] for _ in nums]
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        ans = [-1] * len(nums)
        depth = [0] * len(nums)
        # For each value, the nodes of the current root path that hold it
        path: list[list[int]] = [[] for _ in range(51)]
        stack = [(0, -1, False)]
        while stack:
            node, parent, leaving = stack.pop()
            if leaving:
                path[nums[node]].pop()
                continue
            best = -1
            for value in coprimes[nums[node]]:
                if path[value] and (best == -1 or depth[path[value][-1]] > depth[best]):
                    best = path[value][-1]
            ans[node] = best
            path[nums[node]].append(node)
            stack.append((node, parent, True))
            for child in graph[node]:
                if child != parent:
                    depth[child] = depth[node] + 1
                    stack.append((child, node, False))
        return ans
