class Solution:
    # Time: O(n + k)
    # Space: O(k)
    def can_arrange(self, arr: list[int], k: int) -> bool:
        counts = [0] * k
        for num in arr:
            counts[num % k] += 1
        # Remainder r pairs with k - r, and remainder 0 pairs with itself
        return counts[0] % 2 == 0 and all(counts[r] == counts[k - r] for r in range(1, k))
