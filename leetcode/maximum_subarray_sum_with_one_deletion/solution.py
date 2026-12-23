class Solution:
    # Time: O(n)
    # Space: O(1)
    def maximum_sum(self, arr: list[int]) -> int:
        best = kept = one_deleted = arr[0]
        for i in range(1, len(arr)):
            one_deleted = max(one_deleted + arr[i], kept)
            kept = max(kept + arr[i], arr[i])
            best = max(best, kept, one_deleted)
        return best
