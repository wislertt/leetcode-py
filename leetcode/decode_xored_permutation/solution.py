class Solution:
    # Time: O(n)
    # Space: O(n) for the output and the slice of encoded
    def decode(self, encoded: list[int]) -> list[int]:
        first = 0
        for value in range(1, len(encoded) + 2):
            first ^= value
        # The odd-indexed entries cover perm[1:] exactly once, because n is odd
        for value in encoded[1::2]:
            first ^= value

        perm = [first]
        for value in encoded:
            perm.append(perm[-1] ^ value)
        return perm
