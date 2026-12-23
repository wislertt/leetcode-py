class Solution:
    # Time: O(n)
    # Space: O(n)
    def widest_pair_of_indices(self, nums1: list[int], nums2: list[int]) -> int:
        first_seen = {0: -1}
        balance = best = 0
        for i, (a, b) in enumerate(zip(nums1, nums2, strict=True)):
            balance += a - b
            best = max(best, i - first_seen.setdefault(balance, i))
        return best
