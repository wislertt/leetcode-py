from collections import Counter


class Solution:
    # Time: O(n)
    # Space: O(1), since there are at most 199 distinct value sums
    def stone_game_vi(self, alice_values: list[int], bob_values: list[int]) -> int:
        # Taking a stone swings the score by a + b, so both pick the largest sum first
        counts = Counter(a + b for a, b in zip(alice_values, bob_values, strict=True))
        taken = 0
        alice_sums = 0
        for total in sorted(counts, reverse=True):
            count = counts[total]
            alice_sums += total * ((count + 1 - taken % 2) // 2)
            taken += count
        # Alice's a minus Bob's b equals Alice's (a + b) minus every b
        margin = alice_sums - sum(bob_values)
        return (margin > 0) - (margin < 0)
