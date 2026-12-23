class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def largest_even_sum(self, nums: list[int], k: int) -> int:
        ordered = sorted(nums, reverse=True)
        chosen, rest = ordered[:k], ordered[k:]
        total = sum(chosen)
        if total % 2 == 0:
            return total

        best = -1
        for parity in (0, 1):
            # Swap the smallest chosen of one parity for the largest unused of the other
            dropped = next((x for x in reversed(chosen) if x % 2 == parity), None)
            added = next((x for x in rest if x % 2 != parity), None)
            if dropped is not None and added is not None:
                best = max(best, total - dropped + added)
        return best
