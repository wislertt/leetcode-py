class Solution:
    # Time: O(M log log M + n log M * alpha(M) + n log n), M = max(nums), n = len(nums)
    # Space: O(M + n)
    def gcd_sort(self, nums: list[int]) -> bool:
        limit = max(nums)

        # smallest prime factor of each value up to limit
        spf = list(range(limit + 1))
        for p in range(2, int(limit**0.5) + 1):
            if spf[p] == p:
                for multiple in range(p * p, limit + 1, p):
                    if spf[multiple] == multiple:
                        spf[multiple] = p

        parent = list(range(limit + 1))
        size = [1] * (limit + 1)

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a: int, b: int) -> None:
            a, b = find(a), find(b)
            if a == b:
                return
            if size[a] < size[b]:
                a, b = b, a
            parent[b] = a
            size[a] += size[b]

        for value in set(nums):
            rest = value
            while rest > 1:
                prime = spf[rest]
                union(value, prime)
                while rest % prime == 0:
                    rest //= prime

        return all(find(a) == find(b) for a, b in zip(nums, sorted(nums), strict=True))
