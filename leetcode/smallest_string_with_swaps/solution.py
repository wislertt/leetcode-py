from collections import defaultdict


class Solution:
    # Time: O(n log n + m log n), with m = len(pairs)
    # Space: O(n)
    def smallest_string_with_swaps(self, s: str, pairs: list[list[int]]) -> str:
        parent = list(range(len(s)))

        def find(i: int) -> int:
            while parent[i] != i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i

        for a, b in pairs:
            parent[find(a)] = find(b)

        groups: defaultdict[int, list[int]] = defaultdict(list)
        for i in range(len(s)):
            groups[find(i)].append(i)

        result = list(s)
        for indices in groups.values():
            for i, char in zip(indices, sorted(s[i] for i in indices), strict=True):
                result[i] = char
        return "".join(result)
