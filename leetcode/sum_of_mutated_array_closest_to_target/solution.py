class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def find_best_value(self, arr: list[int], target: int) -> int:
        ordered = sorted(arr)
        remaining = target
        for i, num in enumerate(ordered):
            count = len(ordered) - i
            if num * count >= remaining:
                # remaining / count, rounded to nearest with ties going down
                return (2 * remaining + count - 1) // (2 * count)
            remaining -= num
        return ordered[-1]
