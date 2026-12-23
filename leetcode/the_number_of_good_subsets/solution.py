class Solution:
    # Time: O(n + V * 2^P + log n), V = 30 distinct values, P = 10 primes up to V
    # Space: O(V + 2^P)
    def number_of_good_subsets(self, nums: list[int]) -> int:
        mod = 1_000_000_007
        primes = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29)
        count = [0] * 31
        for num in nums:
            count[num] += 1

        ways = [0] * (1 << len(primes))
        ways[0] = 1
        for value in range(2, 31):
            if not count[value] or any(value % (p * p) == 0 for p in primes[:3]):
                continue
            mask = sum(1 << i for i, p in enumerate(primes) if value % p == 0)
            for used in range(len(ways)):
                if not used & mask:
                    ways[used | mask] = (ways[used | mask] + ways[used] * count[value]) % mod

        return (sum(ways) - 1) * pow(2, count[1], mod) % mod
