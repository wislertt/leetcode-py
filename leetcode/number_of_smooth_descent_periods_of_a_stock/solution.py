class Solution:
    # Time: O(n)
    # Space: O(1)
    def get_descent_periods(self, prices: list[int]) -> int:
        total = run = previous = 0
        for price in prices:
            run = run + 1 if previous - price == 1 else 1
            total += run
            previous = price
        return total
