class Solution:
    # Time: O(n * (26 + log mod)), for n letters: each step sums counts and inverts two numbers
    # Space: O(26) = O(1) beyond the input
    def make_string_sorted(self, s: str) -> int:
        mod = 1_000_000_007
        counts = [0] * 26
        arrangements = 1  # distinct permutations of the suffix seen so far
        rank = 0
        for length, char in enumerate(reversed(s), start=1):
            index = ord(char) - ord("a")
            counts[index] += 1
            arrangements = arrangements * length * pow(counts[index], -1, mod) % mod
            # Permutations of this suffix that start with a smaller letter
            rank += arrangements * sum(counts[:index]) * pow(length, -1, mod)
            rank %= mod
        return rank
