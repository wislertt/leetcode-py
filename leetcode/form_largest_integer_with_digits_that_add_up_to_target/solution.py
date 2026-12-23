class Solution:
    # Time: O(n * target) with n = 9 digits, plus O(target) to rebuild and join the answer
    # Space: O(target)
    def largest_number(self, cost: list[int], target: int) -> str:
        # most digits for each total; unreachable totals stay negative
        unreachable = -target - 1
        best = [0] + [unreachable] * target
        for price in cost:
            for total in range(price, target + 1):
                best[total] = max(best[total], best[total - price] + 1)
        if best[target] < 0:
            return "0"

        digits: list[str] = []
        remaining = target
        for digit in range(9, 0, -1):
            price = cost[digit - 1]
            while remaining >= price and best[remaining - price] == best[remaining] - 1:
                digits.append(str(digit))
                remaining -= price
        return "".join(digits)
