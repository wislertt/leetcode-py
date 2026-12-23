from collections import Counter


class Solution:
    # Time: O(n log n + e + q * (n + e)) for e edges and q queries
    # Space: O(n + e + q)
    def count_pairs(self, n: int, edges: list[list[int]], queries: list[int]) -> list[int]:
        degree = [0] * (n + 1)
        for u, v in edges:
            degree[u] += 1
            degree[v] += 1
        shared = Counter((u, v) if u < v else (v, u) for u, v in edges)
        ordered = sorted(degree[1:])

        answers: list[int] = []
        for query in queries:
            # Two pointers: count pairs whose degree sum exceeds the query
            total, left, right = 0, 0, n - 1
            while left < right:
                if ordered[left] + ordered[right] > query:
                    total += right - left
                    right -= 1
                else:
                    left += 1
            # Drop joined pairs that only exceed it by counting shared edges twice
            total -= sum(
                degree[u] + degree[v] - count <= query < degree[u] + degree[v]
                for (u, v), count in shared.items()
            )
            answers.append(total)
        return answers
