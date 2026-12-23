class Solution:
    # Time: O(n)
    # Space: O(1)
    def num_of_ways(self, n: int) -> int:
        mod = 1_000_000_007
        # Rows with two colors (ABA) and with three colors (ABC)
        two, three = 6, 6
        for _ in range(n - 1):
            two, three = (3 * two + 2 * three) % mod, (2 * two + 2 * three) % mod
        return (two + three) % mod
