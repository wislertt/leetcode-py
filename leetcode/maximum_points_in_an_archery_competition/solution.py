class Solution:
    # Time: O(n * 2^n), n = len(alice_arrows) = 12 scoring sections
    # Space: O(n)
    def maximum_bob_points(self, num_arrows: int, alice_arrows: list[int]) -> list[int]:
        sections = len(alice_arrows)
        best_points = 0
        best_mask = 0
        for mask in range(1 << sections):
            points = 0
            used = 0
            for k, alice in enumerate(alice_arrows):
                if mask >> k & 1:
                    points += k
                    used += alice + 1
            if used <= num_arrows and points > best_points:
                best_points = points
                best_mask = mask

        bob = [alice + 1 if best_mask >> k & 1 else 0 for k, alice in enumerate(alice_arrows)]
        # Spare arrows change no points on the zero-point section.
        bob[0] += num_arrows - sum(bob)
        return bob
