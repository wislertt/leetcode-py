import heapq


class Solution:
    # Time: O(n + m) for n nodes and m edges
    # Space: O(n + m)
    def maximum_score(self, scores: list[int], edges: list[list[int]]) -> int:
        neighbors: list[list[int]] = [[] for _ in scores]
        for a, b in edges:
            neighbors[a].append(b)
            neighbors[b].append(a)
        # Only the 3 best neighbors matter: at most 2 of them can clash with the other side
        top = [heapq.nlargest(3, adjacent, key=scores.__getitem__) for adjacent in neighbors]

        best = -1
        for a, b in edges:
            middle = scores[a] + scores[b]
            for first in top[a]:
                for last in top[b]:
                    if first != b and last != a and first != last:
                        best = max(best, middle + scores[first] + scores[last])
        return best
