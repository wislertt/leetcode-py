class Solution:
    # Time: O(n)
    # Space: O(1)
    def k_concatenation_max_sum(self, arr: list[int], k: int) -> int:
        mod = 1_000_000_007
        best = current = 0

        for _ in range(min(k, 2)):
            for num in arr:
                current = max(0, current + num)
                best = max(best, current)

        # With a positive total, the k - 2 extra copies fit whole between the two scanned ones
        if k > 2:
            best += (k - 2) * max(0, sum(arr))

        return best % mod
