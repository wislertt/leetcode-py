from collections import Counter


class Solution:
    # Time: O(n + m) for n elements and m allowed swaps
    # Space: O(n + m)
    def minimum_hamming_distance(
        self, source: list[int], target: list[int], allowed_swaps: list[list[int]]
    ) -> int:
        neighbors: list[list[int]] = [[] for _ in source]
        for a, b in allowed_swaps:
            neighbors[a].append(b)
            neighbors[b].append(a)

        visited = [False] * len(source)
        distance = 0
        for start in range(len(source)):
            if visited[start]:
                continue
            visited[start] = True
            stack = [start]
            # Positive: a value the component has to spare, negative: one it lacks
            balance: Counter[int] = Counter()
            while stack:
                index = stack.pop()
                balance[source[index]] += 1
                balance[target[index]] -= 1
                for neighbor in neighbors[index]:
                    if not visited[neighbor]:
                        visited[neighbor] = True
                        stack.append(neighbor)
            distance += sum(count for count in balance.values() if count > 0)
        return distance
