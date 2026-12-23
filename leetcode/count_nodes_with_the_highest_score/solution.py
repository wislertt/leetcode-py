class Solution:
    # Time: O(n)
    # Space: O(n)
    def count_highest_score_nodes(self, parents: list[int]) -> int:
        n = len(parents)
        children: list[list[int]] = [[] for _ in range(n)]
        for node in range(1, n):
            children[parents[node]].append(node)

        # breadth-first order puts every parent before its children, without recursion
        order = [0]
        for node in order:
            order.extend(children[node])

        size = [1] * n
        best = 0
        count = 0
        for node in reversed(order):
            score = max(n - 1 - sum(size[child] for child in children[node]), 1)
            for child in children[node]:
                size[node] += size[child]
                score *= size[child]
            if score > best:
                best, count = score, 1
            elif score == best:
                count += 1
        return count
