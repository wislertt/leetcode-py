class Solution:
    # Time: O(n)
    # Space: O(1)
    def max_abs_val_expr(self, arr1: list[int], arr2: list[int]) -> int:
        best = 0
        # |x| = max(x, -x), so the answer is the widest spread over the sign choices
        for sign1, sign2 in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
            low = high = sign1 * arr1[0] + sign2 * arr2[0]
            for i, (a, b) in enumerate(zip(arr1, arr2, strict=True)):
                value = sign1 * a + sign2 * b + i
                low = min(low, value)
                high = max(high, value)
            best = max(best, high - low)
        return best
