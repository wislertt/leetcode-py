class Solution:
    # Time: O(log n)
    # Space: O(1)
    def subtract_product_and_sum(self, n: int) -> int:
        product, total = 1, 0
        while n:
            n, digit = divmod(n, 10)
            product *= digit
            total += digit
        return product - total
