from collections import Counter


class Solution:
    # Time: O(n)
    # Space: O(n)
    def share_candies(self, candies: list[int], k: int) -> int:
        kept = Counter(candies)
        kept.subtract(candies[i] for i in range(k))
        kept = +kept
        best = len(kept)

        # Slide the shared window: one candy returns to us, one leaves
        for i in range(k, len(candies)):
            kept[candies[i - k]] += 1
            kept[candies[i]] -= 1
            if not kept[candies[i]]:
                del kept[candies[i]]
            best = max(best, len(kept))

        return best
