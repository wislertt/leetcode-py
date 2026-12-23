class Solution:
    # Time: O(n * k) with k = 10 letters
    # Space: O(2^k)
    def wonderful_substrings(self, word: str) -> int:
        seen = [0] * 1024
        seen[0] = 1
        mask = total = 0
        for ch in word:
            mask ^= 1 << (ord(ch) - ord("a"))
            total += seen[mask] + sum(seen[mask ^ (1 << bit)] for bit in range(10))
            seen[mask] += 1
        return total
