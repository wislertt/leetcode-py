class Solution:
    # Time: O(n log n * a(n) + q * a(n)), a is the inverse Ackermann function, q = len(queries)
    # Space: O(n + q)
    def are_connected(self, n: int, threshold: int, queries: list[list[int]]) -> list[bool]:
        parent = list(range(n + 1))
        size = [1] * (n + 1)

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for z in range(threshold + 1, n + 1):
            for multiple in range(2 * z, n + 1, z):
                root, other = find(z), find(multiple)
                if root == other:
                    continue
                if size[root] < size[other]:
                    root, other = other, root
                parent[other] = root
                size[root] += size[other]

        return [find(a) == find(b) for a, b in queries]
