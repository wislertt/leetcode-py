class Solution:
    # Time: O(n)
    # Space: O(n)
    def maximum_number(self, num: str, change: list[int]) -> str:
        digits = list(num)
        mutating = False
        for i, digit in enumerate(digits):
            d = int(digit)
            if change[d] > d:
                mutating = True
            elif change[d] < d and mutating:
                break
            if mutating:
                digits[i] = str(change[d])
        return "".join(digits)
