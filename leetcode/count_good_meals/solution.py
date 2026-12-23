class Solution:
    # Time: O(n * log m), n = len(deliciousness), m = largest deliciousness
    # Space: O(n)
    def count_pairs(self, deliciousness: list[int]) -> int:
        mod = 1_000_000_007
        # The largest pair sum is 2 * m, so no larger power of two can be reached
        limit = 2 * max(deliciousness)
        powers = [1 << k for k in range(limit.bit_length())]
        seen: dict[int, int] = {}
        total = 0
        for value in deliciousness:
            total += sum(seen.get(power - value, 0) for power in powers)
            seen[value] = seen.get(value, 0) + 1
        return total % mod
