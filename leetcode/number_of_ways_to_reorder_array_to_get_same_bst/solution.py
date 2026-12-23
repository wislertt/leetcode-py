class Solution:
    # Time: O(n * alpha(n) + log m), m is the modulus
    # Space: O(n)
    def num_of_ways(self, nums: list[int]) -> int:
        mod = 1_000_000_007
        n = len(nums)
        parent = list(range(n + 2))
        size = [0] * (n + 2)

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        # Added in reverse, each value becomes the root over its adjacent value blocks
        sizes_product = 1
        for value in reversed(nums):
            size[value] = 1
            for neighbor in (value - 1, value + 1):
                if size[neighbor]:
                    root = find(neighbor)
                    parent[root] = value
                    size[value] += size[root]
            sizes_product = sizes_product * size[value] % mod

        # A tree has n! / (product of subtree sizes) insertion orders, including nums
        orders = pow(sizes_product, -1, mod)
        for i in range(2, n + 1):
            orders = orders * i % mod
        return (orders - 1) % mod
