class Solution:
    # L is the total path length, s is the shortest path length
    # Time: O(L) expected, with hashed transitions
    # Space: O(s)
    def longest_common_subpath(self, n: int, paths: list[list[int]]) -> int:
        del n

        # Suffix automaton of the shortest path
        edges: list[dict[int, int]] = [{}]
        link = [-1]
        length = [0]
        last = 0
        for city in min(paths, key=len):
            current = len(edges)
            edges.append({})
            link.append(0)
            length.append(length[last] + 1)
            state = last
            while state >= 0 and city not in edges[state]:
                edges[state][city] = current
                state = link[state]
            if state >= 0:
                target = edges[state][city]
                if length[target] == length[state] + 1:
                    link[current] = target
                else:
                    clone = len(edges)
                    edges.append(edges[target].copy())
                    link.append(link[target])
                    length.append(length[state] + 1)
                    while state >= 0 and edges[state].get(city) == target:
                        edges[state][city] = clone
                        state = link[state]
                    link[target] = link[current] = clone
            last = current

        # Counting sort of the states by length, so suffix links can be processed bottom up
        buckets: list[list[int]] = [[] for _ in range(max(length) + 1)]
        for state, size in enumerate(length):
            buckets[size].append(state)
        order = [state for bucket in reversed(buckets[1:]) for state in bucket]

        common = length.copy()
        for path in paths:
            best = [0] * len(edges)
            state = matched = 0
            for city in path:
                while state and city not in edges[state]:
                    state = link[state]
                    matched = length[state]
                if city in edges[state]:
                    state = edges[state][city]
                    matched += 1
                    best[state] = max(best[state], matched)
            for child in order:
                if best[child]:
                    parent = link[child]
                    best[parent] = length[parent]
                common[child] = min(common[child], best[child])

        # The root has length 0, so it covers the case with no common city
        return max(common)
