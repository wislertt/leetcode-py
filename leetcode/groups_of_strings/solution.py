from collections import Counter


class Solution:
    # Time: O(n * L * alpha(n)), n words of at most L = 26 letters, building the masks included
    # Space: O(n * L) for the keys made by deleting one letter
    def group_strings(self, words: list[str]) -> list[int]:
        counts = Counter(sum(1 << (ord(c) - ord("a")) for c in word) for word in words)
        parent = {mask: mask for mask in counts}
        size = dict(counts)

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(x: int, y: int) -> None:
            x, y = find(x), find(y)
            if x == y:
                return
            if size[x] < size[y]:
                x, y = y, x
            parent[y] = x
            size[x] += size[y]

        # Masks that share a one-letter deletion differ by one replacement
        owner: dict[int, int] = {}
        for mask in counts:
            rest = mask
            while rest:
                bit = rest & -rest
                rest ^= bit
                key = mask ^ bit
                if key in counts:
                    union(mask, key)
                union(mask, owner.setdefault(key, mask))

        roots = [mask for mask in counts if find(mask) == mask]
        return [len(roots), max(size[root] for root in roots)]
