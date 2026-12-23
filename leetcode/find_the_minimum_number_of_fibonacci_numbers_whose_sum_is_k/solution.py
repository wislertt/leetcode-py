class Solution:
    # Time: O(log k)
    # Space: O(1)
    def find_min_fibonacci_numbers(self, k: int) -> int:
        smaller, larger = 1, 1
        while larger <= k:
            smaller, larger = larger, smaller + larger

        count = 0
        while k:
            if smaller <= k:
                k -= smaller
                count += 1
            smaller, larger = larger - smaller, smaller
        return count
